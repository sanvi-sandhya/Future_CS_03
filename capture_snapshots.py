"""Capture textual request/response snapshots for demo APIs.

Saves a plain-text file per endpoint into the `screenshots/` folder with
request metadata, response headers, and response body. This is read-only
and intended for documentation/evidence purposes only.
"""
import os
import json
import requests
from urllib.parse import urlparse

try:
    from analysis import TARGET_APIS
except Exception:
    # fallback: small default list
    TARGET_APIS = {
        "JSONPlaceholder": {
            "base": "https://jsonplaceholder.typicode.com",
            "endpoints": ["/posts", "/comments", "/users/1"],
        },
        "ReqRes": {
            "base": "https://reqres.in/api",
            "endpoints": ["/users?page=2", "/unknown"],
        },
    }


OUT_DIR = os.path.join(os.path.dirname(__file__), "screenshots")
os.makedirs(OUT_DIR, exist_ok=True)


def safe_name(url: str) -> str:
    name = url.replace("https://", "").replace("http://", "")
    for ch in ("/", "?", "=", "&", ":"):
        name = name.replace(ch, "_")
    return name


def capture():
    s = requests.Session()
    for svc, info in TARGET_APIS.items():
        base = info.get("base")
        for ep in info.get("endpoints", []):
            url = base + ep
            try:
                resp = s.get(url, timeout=15)
            except Exception as e:
                out_path = os.path.join(OUT_DIR, safe_name(url) + ".txt")
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(f"URL: {url}\nERROR: {e}\n")
                print("Captured error for", url)
                continue

            name = safe_name(url)
            out_path = os.path.join(OUT_DIR, name + ".txt")

            # Prepare request info by building a PreparedRequest
            prep = requests.Request('GET', url).prepare()

            with open(out_path, "w", encoding="utf-8") as f:
                f.write(f"# Request Snapshot\n")
                f.write(f"Service: {svc}\n")
                f.write(f"URL: {url}\n")
                f.write(f"Method: GET\n\n")
                f.write("-- Request Headers --\n")
                for k, v in prep.headers.items():
                    f.write(f"{k}: {v}\n")
                f.write("\n")
                f.write("# Response Snapshot\n")
                f.write(f"Status: {resp.status_code}\n\n")
                f.write("-- Response Headers --\n")
                for k, v in resp.headers.items():
                    f.write(f"{k}: {v}\n")
                f.write("\n")
                f.write("-- Response Body (truncated to 20000 chars) --\n")
                body = resp.text
                if len(body) > 20000:
                    body = body[:20000] + "\n...TRUNCATED..."
                f.write(body)

            # Also save JSON pretty if applicable
            try:
                j = resp.json()
                json_path = os.path.join(OUT_DIR, name + ".json")
                with open(json_path, "w", encoding="utf-8") as jf:
                    json.dump(j, jf, indent=2)
            except Exception:
                pass

            print("Captured:", url, "->", out_path)


if __name__ == '__main__':
    capture()
