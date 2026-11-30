import json, os, urllib.request, urllib.error

HOST = "brew.godedi.net"
KEY = "8f9e4d3c2b1a0987654321fedcba9876"
CATALOG_PATH = "web-app/src/data/brew_catalog.json"
STATIC_ROUTES = ["/", "/methodology/", "/about/", "/contact/", "/privacy-policy/", "/affiliate-disclosure/"]

def main():
    urls = [f"https://{HOST}{r}" for r in STATIC_ROUTES]
    if os.path.exists(CATALOG_PATH):
        with open(CATALOG_PATH, "r", encoding="utf-8") as f:
            for item in json.load(f):
                if item.get("slug"):
                    urls.append(f"https://{HOST}/{item['slug']}/")
    payload = {"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"[IndexNow OK] {HOST}: HTTP {resp.status} ({len(urls)} URLs submitted)")
    except urllib.error.HTTPError as e:
        print(f"[IndexNow HTTP {e.code}] {HOST}: {e.read().decode('utf-8', errors='ignore')}")

if __name__ == "__main__":
    main()