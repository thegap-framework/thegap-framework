"""Notify IndexNow (Bing, Yandex, Naver, Seznam…) about pages changed in this push.
Only URLs listed in the sitemap whose source file changed are sent."""
import json, os, re, subprocess, sys, urllib.request
base, smap, root, key, keyloc = (os.environ[k] for k in ("SITE_BASE","SITEMAP","ROOT","INDEXNOW_KEY","KEY_LOCATION"))
before, after = os.environ.get("BEFORE",""), os.environ["GITHUB_SHA"]
if not before or set(before) == {"0"}:
    print("No previous commit to compare; nothing sent."); sys.exit(0)
changed = set(subprocess.check_output(["git","diff","--name-only",before,after], text=True).split())
locs = re.findall(r"<loc>([^<]+)</loc>", open(smap, encoding="utf-8").read())
urls = []
for loc in locs:
    path = loc[len(base):].strip("/")
    cands = [f"{root}{path}/index.html" if path else f"{root}index.html", f"{root}{path}.html"]
    if any(c in changed for c in cands): urls.append(loc)
if not urls:
    print("No sitemap page changed; nothing sent."); sys.exit(0)
host = re.match(r"https?://([^/]+)", base).group(1)
for i in range(0, len(urls), 10000):
    body = json.dumps({"host": host, "key": key, "keyLocation": keyloc, "urlList": urls[i:i+10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow HTTP {r.status} for {len(urls[i:i+10000])} URLs")
for u in urls[:20]: print(" ", u)
