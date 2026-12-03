"""Verify the running image against public publisher work-title searches."""
import json
import time
from urllib.error import URLError
from urllib.parse import urlencode, urlparse
from urllib.request import urlopen

BASE = "http://127.0.0.1:8080"
CASES = (
    ("dongman comics", "再婚皇后", "www.dongmanmanhua.cn"),
    ("dongman comics", "非人哉", "www.dongmanmanhua.cn"),
    ("tencent comics", "一人之下", "ac.qq.com"),
    ("tencent comics", "斗破苍穹", "ac.qq.com"),
)


def get(path, params=None):
    with urlopen(BASE + path + ("?" + urlencode(params) if params else ""), timeout=15) as result:
        return json.load(result)


def main():
    for _ in range(25):
        try:
            config = get("/config")
            break
        except (URLError, TimeoutError):
            time.sleep(2)
    else:
        raise SystemExit("SearXNG did not start")
    registered = {engine["name"] for engine in config["engines"]}
    assert {name for name, _, _ in CASES} <= registered, registered

    hits = set()
    for engine, title, host in CASES:
        payload = get("/search", {"q": title + " 漫画", "format": "json",
                                  "language": "zh-CN", "engines": engine})
        rows = payload["results"]
        exact = [row for row in rows
                 if title == row["title"] and urlparse(row["url"]).hostname == host]
        print(f"{engine} / {title}: {len(rows)} results, {len(exact)} exact; "
              f"upstream errors: {payload.get('unresponsive_engines', [])}", flush=True)
        if exact:
            hits.add(engine)

    assert hits == {name for name, _, _ in CASES}, f"No exact title for at least one publisher: {hits}"
    combined = get("/search", {"q": "再婚皇后 漫画", "format": "json", "language": "zh-CN"})
    assert any("dongman comics" in row.get("engines", []) for row in combined["results"]), combined.get("unresponsive_engines")
    print(f"Combined search: {len(combined['results'])} results, includes the new publisher source.")


if __name__ == "__main__":
    main()
