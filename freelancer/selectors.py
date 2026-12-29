# XPath for project links on search results (a[1]..a[20] under first result card)
PROJECT_LINKS_BASE_XPATH = (
    "/html/body/app-root/app-logged-in-shell/div/fl-container/main/div/"
    "app-search/app-search-projects/div/fl-container/div/div[2]/"
    "app-search-results/fl-card/div/div[2]/app-search-results-projects/div"
)
PROJECT_LINKS_MAX = 20

# Project view pages are anchored on the <app-project-view-logged-in> component
# instead of the full /html/body/app-root/... path. Freelancer inserted extra
# <div><div> wrappers between <app-project-view-logged-in-wrapper> and
# <app-project-view-logged-in> (Dec 2026), which broke every absolute XPath
# (title, details, bidder count, budget, sealed bid, submit button, ...).
PROJECT_VIEW_ROOT = "//app-project-view-logged-in/"

# XPath for project view page (title and description)
PROJECT_VIEW_TITLE_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-header/div/fl-container[1]/fl-grid/fl-col[1]/div/"
    "app-project-title/h1/span[2]"
)
PROJECT_VIEW_DETAILS_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/"
    "fl-grid/fl-col[1]/app-project-details-card/fl-card/div/div/"
    "app-project-details-description/div"
)
PROJECT_BIDDERS_COUNT_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-header/div/fl-container[1]/fl-grid/fl-col[2]/"
    "app-project-summary/div/div[1]/p[2]"
)

# Fallback: whole summary block ("Bids 19 Average bid $6,227 USD")
PROJECT_SUMMARY_XPATH = "//app-project-view-header//app-project-summary"

# Skill tags on the current project (scoped to exclude navigation and footer links)
PROJECT_SKILLS_XPATH = (
    "//*[self::app-project-view-logged-in or self::app-project-view-logged-out]"
    "//a[contains(@href, '/jobs/') and "
    "(ancestor::fl-tag or ancestor::*[contains(@fltrackinglabel, 'SkillTag')] "
    "or ancestor::*[contains(local-name(), 'project-skill') or contains(local-name(), 'job-list')])]"
)

# Bid form (project view)
PROJECT_BUDGET_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/"
    "fl-grid/fl-col[1]/app-project-details-card/fl-card/div/div/h2/div/div[2]/"
    "app-project-details-budget/div/p"
)
BID_AMOUNT_INPUT_XPATH = '//*[@id="bidAmountInput"]'
BID_TEXTAREA_XPATH = '//*[@id="descriptionTextArea"]'
COMPLETE_PROFILE_TITLE_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/"
    "fl-grid/fl-col[1]/app-project-details-freelancer/app-project-banner/div/"
    'app-bid-steps/fl-card/div/div/h3[normalize-space()="Complete your profile"]'
)
COMPLETE_PROFILE_TITLE_TEXT = "Complete your profile"
# Question area: container that lists existing questions (check for user id in descendants)
QUESTION_AREA_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/"
    "fl-grid/fl-col[1]/app-project-clarification-board/fl-card/div/div/fl-comments"
)
QUESTION_TEXTAREA_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/fl-grid/"
    "fl-col[1]/app-project-clarification-board/fl-card/div/div/fl-comments/"
    "fl-comments-form/div/div/div[1]/fl-auto-complete/fl-auto-complete-rich-text/"
    "fl-auto-complete-input/fl-textarea/div[1]/textarea"
)
QUESTION_SUBMIT_BUTTON_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/fl-grid/"
    "fl-col[1]/app-project-clarification-board/fl-card/div/div/fl-comments/"
    "fl-comments-form/div/div/div[2]/div/fl-button[2]/button"
)
SEALED_BID_BUTTON_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/"
    "fl-grid/fl-col[1]/app-project-details-freelancer/app-bid-form/fl-card/"
    "div/div[2]/app-upgrades-bid-form/fl-list/"
    'fl-list-item[@fltrackinglabel="BidFormUpgrades.Sealed"]'
)
BID_SUBMIT_BUTTON_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-details/fl-page-layout/fl-container/fl-page-layout-single/"
    "fl-grid/fl-col[1]/app-project-details-freelancer/app-bid-form/fl-card/"
    "div/div[2]/div[2]/fl-button/button"
)

# After submitting bid: message shown when bid is inconsistent with profile
BID_INCONSISTENT_MESSAGE_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-proposals-wrapper/app-project-view-proposals/fl-page-layout/"
    "fl-container/fl-page-layout-single/fl-grid/fl-col[1]/"
    "app-bid-list-filtering-wrapper/app-bid-list/div/div/div[2]/div/h1/span[1]"
)
BID_INCONSISTENT_MESSAGE_TEXT = "Your bid appears inconsistent with your profile"
RETRACT_BID_BUTTON_XPATH = (
    f"{PROJECT_VIEW_ROOT}"
    "app-project-view-proposals-wrapper/app-project-view-proposals/fl-page-layout/"
    "fl-container/fl-page-layout-single/fl-grid/fl-col[1]/"
    "app-bid-list-filtering-wrapper/app-bid-list/div/div/div[3]/app-bid-card/fl-card/"
    "div/div/fl-bid-pattern-card/div/div[2]/div[2]/fl-bid-pattern-card-actions/"
    "app-bid-card-actions-pattern/div[2]/div/fl-button[1]/button"
)
RETRACT_BID_CONFIRM_BUTTON_XPATH = (
    "/html/body/app-root/fl-modal/div/div/div/ng-component/div/div/fl-button[2]/button"
)
