"""Map a Steal My Guide pin to its World City Trail city-guides URL.

Used when repointing the queued SMG posts after the rebrand to
World City Trail City Guides. stealmyguide.com is being retired with
no redirect, so every queued pinLink must move to worldcitytrail.com.
"""
import unicodedata
import re

GENERIC = "https://worldcitytrail.com/city-guides/"

# WCT uses the short city name in product slugs, confirmed against its
# live scavenger-hunt pages.
OVERRIDES = {
    "Palma de Mallorca": "palma",
    "Rothenburg ob der Tauber": "rothenburg",
}

# Destinations with no World City Trail city page found. These fall back
# to the guides index rather than a guessed 404.
NO_WCT_PAGE = {
    "Cinque Terre",
    "Lake Bled",
    "Lake Como",
    "Gran Canaria",
    "Santiago de Compostela",
}


def slug(city):
    s = city.replace("ß", "ss").replace("ł", "l").replace("Ł", "L")
    s = s.replace("ø", "o").replace("Ø", "O").replace("æ", "ae").replace("œ", "oe")
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s


def guide_url(city):
    """The WCT city-guides URL for this city, or the generic index."""
    if city in NO_WCT_PAGE:
        return GENERIC
    s = OVERRIDES.get(city) or slug(city)
    return f"https://worldcitytrail.com/product/{s}-city-guides/"


def fix_caption(text):
    """Swap the retired brand's hashtags for the new ones. Price stays at 4.99."""
    text = text.replace("#stealmyguide", "#worldcitytrail")
    text = text.replace("#dontsearchsteal", "#cityguides")
    return text
