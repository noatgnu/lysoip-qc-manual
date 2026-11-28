AUTHOR = "Lyso-IP QC Framework"
SITENAME = "Lyso-IP QC Framework Manual"
SITEURL = ""
RELATIVE_URLS = True

PATH = "manual"
OUTPUT_PATH = "output"
TIMEZONE = "UTC"
DEFAULT_LANG = "en"

ARTICLE_PATHS = []
PAGE_PATHS = ["."]
PAGE_SAVE_AS = "{slug}.html"
PAGE_URL = "{slug}.html"

STATIC_PATHS = ["images"]

DIRECT_TEMPLATES = []
DISPLAY_PAGES_ON_MENU = True
DEFAULT_PAGINATION = False
FEED_ALL_ATOM = None
FEED_ALL_RSS = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None

PAGE_ORDER_BY = "basename"

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.extra": {},
        "markdown.extensions.toc": {},
    },
    "output_format": "html5",
}
