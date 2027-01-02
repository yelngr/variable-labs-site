"""index.html is the only page to edit. Run `python3 tools/build.py` after editing it:
it writes a real file for each address, with that page's own title and description."""
import html, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
base = (root / "index.html").read_text()
SITE = "https://variablelabs.co"
OG = re.search(r'property="og:image" content="([^"]*)"', base)[1]
PAGES = {
    "calculator": ("Variable Graphing Calculator | AI Graphing Calculator with a Camera | Variable Labs", "Variable Graphing Calculator",
        "A graphing calculator with a camera and AI built in. Scan a problem on the back, read a hint or the full steps on the front. Built by hand in Los Angeles. Pre-order for $319."),
    "eraser": ("Variable Eraser | An Eraser with a Camera and AI | Variable Labs", "Variable Eraser",
        "A working eraser with a camera and screen built in. Hold it over a problem, let go, and read the answer on top. Coming soon. Join the waitlist to hear first."),
    "app": ("The Variable app | Variable Labs", "The Variable app",
        "Every scan from your Variable calculator or eraser, saved in one app. Look back at the steps and ask follow-up questions."),
    "pricing": None,   # the home page, opened at pricing
    "checkout": None,  # the bag, kept out of search
}
def sub(s, pattern, value):
    s, n = re.subn(pattern, lambda m: m[1] + html.escape(value, quote=True).replace("&#x27;", "'") + m[2], s, count=1)
    assert n == 1, pattern
    return s
for name, meta in PAGES.items():
    s = base
    if meta:
        title, short, text = meta
        url = f"{SITE}/{name}/"  # GitHub Pages sends /eraser to /eraser/, so search engines get the final address
        s = sub(s, r"(<title>)[^<]*(</title>)", title)
        s = sub(s, r'(<meta name="description" content=")[^"]*(")', text)
        s = sub(s, r'(<link rel="canonical" href=")[^"]*(")', url)
        s = sub(s, r'(<meta property="og:url" content=")[^"]*(")', url)
        s = sub(s, r'(<meta property="og:title" content=")[^"]*(")', short)
        s = sub(s, r'(<meta property="og:description" content=")[^"]*(")', text)
    elif name == "checkout":
        s = s.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    (root / name).mkdir(exist_ok=True)
    (root / name / "index.html").write_text(s)
# short links for bios and messages: they remember where the visitor came from, then open the eraser page
for name in ("ig", "tiktok", "dm"):
    (root / name).mkdir(exist_ok=True)
    (root / name / "index.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Variable Eraser | Variable Labs</title><meta property="og:title" content="Variable Eraser"><meta property="og:description" content="It's an eraser with AI inside. Join the waitlist and get in 2 hours early."><meta property="og:image" content="{OG}"><link rel="canonical" href="{SITE}/eraser/">
<script>try{{sessionStorage.setItem("vl_from","{name}")}}catch(e){{}}location.replace("/eraser/")</script><noscript><meta http-equiv="refresh" content="0;url=/eraser/"></noscript><style>body{{background:#dbdad7}}</style></head><body><a href="/eraser/" style="color:#222">Variable Eraser</a></body></html>
''')
print("built", ", ".join(PAGES))
