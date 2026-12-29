import html
import os
import re
import unicodedata
from dataclasses import dataclass
from typing import Iterable, Optional
from urllib.parse import unquote, urlsplit

from config import project_filter_rules as rules


@dataclass(frozen=True)
class FilterDecision:
    allowed: bool
    reason: str


def normalize(text: Optional[str]) -> str:
    text = html.unescape(text or "").lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(re.sub(r"(?:[^\w+#]|_)+", " ", text).split())


def filter_enabled() -> bool:
    raw = os.environ.get("IT_ONLY_FILTER", "").strip().lower()
    return raw not in {"0", "false", "no", "off"}


def _list(name: str) -> tuple[str, ...]:
    values = list(getattr(rules, name))
    extra = os.environ.get(f"IT_FILTER_EXTRA_{name}", "")
    values.extend(v.strip() for v in extra.split(",") if v.strip())
    return tuple(normalize(v) for v in values if normalize(v))


def _match(text: str, keywords: Iterable[str]) -> Optional[str]:
    padded = f" {text} "
    for keyword in keywords:
        if f" {keyword} " in padded or f" {keyword}s " in padded:
            return keyword
    return None


def _matches(text: str, keywords: Iterable[str]) -> list[str]:
    padded = f" {text} "
    return [k for k in keywords if f" {k} " in padded or f" {k}s " in padded]


def parse_project_url(url: str) -> tuple[str, str]:
    """Return (category, project slug); some project URLs have no category."""
    parts = [unquote(p) for p in urlsplit(url or "").path.split("/") if p]
    if "projects" not in parts:
        return "", ""
    rest = parts[parts.index("projects") + 1 :]
    if not rest:
        return "", ""
    if len(rest) >= 2 and rest[1] not in {"details", "proposals", "bids"}:
        return normalize(rest[0]), normalize(rest[1])
    return "", normalize(rest[0])


def _denied_label(label: str, denied: set[str], allowed: set[str]) -> bool:
    if label in denied:
        return True
    if label in allowed:
        return False
    return any(
        label == suffix or label.endswith(" " + suffix)
        for suffix in (normalize(s) for s in rules.DENIED_CATEGORY_SUFFIXES)
    )


def classify_project(
    title: str,
    description: str,
    url: str,
    skills: Iterable[str] = (),
) -> FilterDecision:
    """Classify a project as IT. Denied signals win; uncertain projects are skipped."""
    title_n = normalize(title)
    desc_n = normalize(description)
    category, slug = parse_project_url(url)
    skills_n = list(dict.fromkeys(n for n in (normalize(s) for s in skills) if n))

    allow_categories = set(_list("ALLOWED_CATEGORIES"))
    deny_categories = set(_list("DENIED_CATEGORIES"))
    allow_skills = (allow_categories - deny_categories) | set(_list("ALLOWED_SKILLS"))
    deny_skills = deny_categories | set(_list("DENIED_SKILLS"))

    if category and _denied_label(category, deny_categories, allow_categories):
        return FilterDecision(False, f"non-IT category={category.replace(' ', '-')!r}")

    denied = _list("DENIED_KEYWORDS")
    for source, text, keywords in (
        ("title", title_n, denied + _list("DENIED_TITLE_KEYWORDS")),
        ("URL", slug, denied + _list("DENIED_TITLE_KEYWORDS")),
        ("description", desc_n, denied),
    ):
        hit = _match(text, keywords)
        if hit:
            return FilterDecision(False, f"non-IT keyword={hit!r} in {source}")

    it_skills = [s for s in skills_n if s in allow_skills and s not in deny_skills]
    non_it_skills = [s for s in skills_n if _denied_label(s, deny_skills, allow_skills)]
    if non_it_skills and len(non_it_skills) >= len(it_skills):
        return FilterDecision(
            False,
            f"non-IT skills={', '.join(non_it_skills)!r} "
            f"(non-IT={len(non_it_skills)}, IT={len(it_skills)})",
        )

    allowed_keywords = _list("ALLOWED_KEYWORDS")
    hit = _match(title_n, allowed_keywords)
    if hit:
        return FilterDecision(True, f"IT keyword={hit!r} in title")
    if category and category in allow_categories:
        return FilterDecision(True, f"IT category={category.replace(' ', '-')!r}")

    description_hits = _matches(desc_n, allowed_keywords)
    if it_skills and (description_hits or len(it_skills) >= 2):
        return FilterDecision(True, f"IT skills={', '.join(it_skills)!r}")
    if len(description_hits) >= 2:
        return FilterDecision(
            True, f"IT keywords in description={', '.join(description_hits[:3])!r}"
        )

    return FilterDecision(False, "uncertain: no clear IT category, skills, or keywords")
