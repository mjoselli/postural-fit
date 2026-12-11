"""Language choice, shared by _build.py and _build_uni.py.

The English pages are the default (x-default): on a first visit they send people whose browser prefers one of the
other app languages to that version. A language picked in a menu (any link with hreflang) is remembered and wins over
the browser. No redirect when arriving from another page of this site, or for crawlers, so every version stays
reachable and indexed. Pages in other languages never redirect: a link to /de/ always opens /de/.
"""
import json

KEY = "pf-lang"


def redirect(targets: dict) -> str:
    """Head script for an English page. targets: language code -> relative URL of that version."""
    return f"""<script>
(function () {{
  var t = {json.dumps(targets)};
  if (/bot|crawl|spider|slurp|preview|lighthouse/i.test(navigator.userAgent)) return;
  if (document.referrer.indexOf(location.origin + "/postural-fit/") === 0) return;
  var saved = null;
  try {{ saved = localStorage.getItem("{KEY}"); }} catch (e) {{}}
  var langs = saved ? [saved] : (navigator.languages || [navigator.language || ""]);
  for (var i = 0; i < langs.length; i++) {{
    var c = String(langs[i]).slice(0, 2).toLowerCase();
    if (c === "en") return;
    if (t[c]) {{ location.replace(t[c] + location.hash); return; }}
  }}
}})();
</script>"""


REMEMBER = f"""<script>
document.addEventListener("click", function (e) {{
  var a = e.target.closest && e.target.closest("a[hreflang]");
  if (a) try {{ localStorage.setItem("{KEY}", a.getAttribute("hreflang")); }} catch (x) {{}}
}});
</script>"""

# Social accounts: one per language (en is also used by the languages without their own account).
SOCIAL = {
    "en": ("postural.fit.app", "posturalfitapp"),
    "pt": ("postural.fit.pt", "posturalfitpt"),
    "es": ("postural.fit.es", "posturalfites"),
}


def social_urls(l: str) -> list:
    ig, fb = SOCIAL.get(l, SOCIAL["en"])
    return [f"https://www.instagram.com/{ig}/", f"https://www.facebook.com/{fb}", f"https://www.threads.com/@{ig}"]


def social(l: str, sep: str = "") -> str:
    """Footer links to this language's Instagram, Facebook and Threads."""
    return sep.join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>'
                    for n, u in zip(("Instagram", "Facebook", "Threads"), social_urls(l)))


if __name__ == "__main__":
    assert "postural.fit.pt" in social("pt") and "posturalfites" in social("es") and "postural.fit.app" in social("de")
    s = redirect({"pt": "pt/"})
    assert '"pt": "pt/"' in s and "location.replace" in s and KEY in REMEMBER
    print("ok")
