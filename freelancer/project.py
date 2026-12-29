import logging
import os
from urllib.parse import unquote, urlsplit

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from freelancer.selectors import (
    PROJECT_SKILLS_XPATH,
    PROJECT_VIEW_DETAILS_XPATH,
    PROJECT_VIEW_TITLE_XPATH,
)

logger = logging.getLogger(__name__)


def get_project_title_and_details(
    driver: webdriver.Chrome, timeout: int = 10
) -> tuple[str, str]:
    """Get title and full details text from current project page. Details include all child text."""
    title = ""
    details = ""
    try:
        title_el = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.XPATH, PROJECT_VIEW_TITLE_XPATH))
        )
        title = (title_el.text or "").strip()
    except Exception:
        pass
    try:
        # The description renders after the title; wait for non-empty text.
        details_el = WebDriverWait(driver, timeout).until(
            lambda d: next(
                (
                    el
                    for el in d.find_elements(By.XPATH, PROJECT_VIEW_DETAILS_XPATH)
                    if (el.text or "").strip()
                ),
                False,
            )
        )
        details = (details_el.text or "").strip()
    except Exception:
        pass
    return title, details


def get_project_skills(driver: webdriver.Chrome) -> list[str]:
    """Read this project's skill tags, falling back to the public project API."""
    try:
        skills = []
        for el in driver.find_elements(By.XPATH, PROJECT_SKILLS_XPATH):
            text = (el.text or el.get_attribute("textContent") or "").strip()
            if text and text not in skills:
                skills.append(text)
        if skills:
            return skills
    except Exception as e:
        logger.warning("Could not read project skill tags error=%s", type(e).__name__)

    try:
        parts = [p for p in urlsplit(driver.current_url).path.split("/") if p]
        rest = parts[parts.index("projects") + 1 :]
        if rest and rest[-1] in {"details", "proposals", "bids"}:
            rest = rest[:-1]
        if rest:
            proxy = os.environ.get("PROXY", "").strip()
            response = requests.get(
                "https://www.freelancer.com/api/projects/0.1/projects/",
                params={"seo_urls[]": unquote("/".join(rest)), "job_details": "true"},
                proxies={"http": proxy, "https": proxy} if proxy else None,
                timeout=10,
            )
            response.raise_for_status()
            projects = (response.json().get("result") or {}).get("projects") or []
            if isinstance(projects, dict):
                projects = list(projects.values())
            if projects:
                return [
                    job["name"]
                    for job in projects[0].get("jobs") or []
                    if isinstance(job, dict) and job.get("name")
                ]
    except Exception as e:
        logger.warning("Could not fetch project skills error=%s", type(e).__name__)
    logger.warning("No project skills found; classifying with URL, title, and description")
    return []
