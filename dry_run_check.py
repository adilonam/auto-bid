"""Read-only check of the Freelancer project-page selectors. Never submits a bid.

Usage (conda activate auto-bid):
    python dry_run_check.py [project_url ...]

Without arguments it picks a few active projects from the public Freelancer API.
For each project it opens the page headless (using PROXY from .env and the saved
cookies, which are never modified or printed), reads title / bidder count /
budget with the same code the bot uses, checks that the bid form elements exist,
and compares the bidder count with the API's bid_stats.bid_count.
"""
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import os

load_dotenv()

from browser.cookies import load_cookies  # noqa: E402
from config import COOKIES_FILE, LOGIN_URL  # noqa: E402
from freelancer.bid import _get_project_bidders_count  # noqa: E402
from freelancer.project import get_project_title_and_details  # noqa: E402
from freelancer.selectors import (  # noqa: E402
    BID_AMOUNT_INPUT_XPATH,
    BID_SUBMIT_BUTTON_XPATH,
    BID_TEXTAREA_XPATH,
    PROJECT_BUDGET_XPATH,
    SEALED_BID_BUTTON_XPATH,
)

API = "https://www.freelancer.com/api/projects/0.1/projects/"


def _present(driver, xpath: str) -> bool:
    return bool(driver.find_elements(By.XPATH, xpath))


def _api_project(url: str) -> dict:
    seo = url.split("/projects/", 1)[1].removesuffix("/details").strip("/")
    r = requests.get(API, params={"seo_urls[]": seo, "compact": "true"}, timeout=30)
    projects = r.json().get("result", {}).get("projects", [])
    return projects[0] if projects else {}


def _default_urls(n: int = 5) -> list[str]:
    r = requests.get(
        API + "active/",
        params={"limit": n, "compact": "true", "sort_field": "time_updated"},
        timeout=30,
    )
    return [
        f"https://www.freelancer.com/projects/{p['seo_url']}/details"
        for p in r.json()["result"]["projects"]
    ]


def main() -> int:
    urls = sys.argv[1:] or _default_urls()
    options = Options()
    for arg in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
                "--window-size=1600,1200"):
        options.add_argument(arg)
    proxy = os.environ.get("PROXY", "").strip()
    if proxy:
        options.add_argument(f"--proxy-server={proxy}")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()), options=options
    )
    failures = 0
    try:
        driver.get(LOGIN_URL)
        load_cookies(driver, Path(COOKIES_FILE))
        driver.get("https://www.freelancer.com/dashboard")
        time.sleep(4)
        for url in urls:
            driver.get(url)
            title, details = get_project_title_and_details(driver)
            wait_s = int(os.environ.get("WAIT_TIMEOUT_SECONDS", "8"))
            try:  # same wait the bot does for the bid textarea
                WebDriverWait(driver, wait_s).until(
                    EC.presence_of_element_located((By.XPATH, BID_TEXTAREA_XPATH))
                )
            except TimeoutException:
                pass
            bidders = _get_project_bidders_count(driver)
            budget_els = driver.find_elements(By.XPATH, PROJECT_BUDGET_XPATH)
            budget = (budget_els[0].text.strip() if budget_els else "")
            api_bids = _api_project(url).get("bid_stats", {}).get("bid_count")
            ok = bool(title) and bidders is not None and bool(details)
            failures += 0 if ok else 1
            print(f"{'OK  ' if ok else 'FAIL'} {url}")
            print(f"     title={title[:50]!r} details_len={len(details)}")
            print(f"     bidders_on_page={bidders} api_bid_count={api_bids} budget={budget!r}")
            print(
                "     bid form: textarea=%s amount_input=%s sealed_btn=%s submit_btn=%s"
                % (
                    _present(driver, BID_TEXTAREA_XPATH),
                    _present(driver, BID_AMOUNT_INPUT_XPATH),
                    _present(driver, SEALED_BID_BUTTON_XPATH),
                    _present(driver, BID_SUBMIT_BUTTON_XPATH),
                )
            )
    finally:
        driver.quit()
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
