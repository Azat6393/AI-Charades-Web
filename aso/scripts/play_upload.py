"""Upload aso/google-play/metadata/android/* to Google Play via the Android Publisher API.

Auth: gcloud Application Default Credentials with the androidpublisher scope
(gcloud auth application-default login --scopes=https://www.googleapis.com/auth/androidpublisher,https://www.googleapis.com/auth/cloud-platform).
The token is read from gcloud and never printed.

    python3 aso/scripts/play_upload.py read       # list current listings (opens and discards an edit)
    python3 aso/scripts/play_upload.py validate   # stage all listings, ask Play to validate, discard
    python3 aso/scripts/play_upload.py commit     # stage all listings and commit (goes to review/live)
"""
import json
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

PACKAGE = "ai.charades.game"
# Google Cloud project with androidpublisher.googleapis.com enabled; ADC user credentials need one as quota project.
QUOTA_PROJECT = "play-console-cli-z4bg"
API = f"https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{PACKAGE}"
META = Path(__file__).resolve().parent.parent / "google-play" / "metadata" / "android"


def token():
    return subprocess.run(["gcloud", "auth", "application-default", "print-access-token"],
                          capture_output=True, text=True, check=True).stdout.strip()


def call(method, url, tok, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {tok}", "Content-Type": "application/json",
        "x-goog-user-project": QUOTA_PROJECT})
    try:
        with urllib.request.urlopen(req) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")
        raise SystemExit(f"{method} {url.replace(API, '')} -> HTTP {e.code}\n{detail[:1500]}")


def local_listings():
    out = {}
    for d in sorted(p for p in META.iterdir() if p.is_dir()):
        read = lambda f: (d / f).read_text(encoding="utf-8").strip()
        out[d.name] = {"language": d.name, "title": read("title.txt"),
                       "shortDescription": read("short_description.txt"),
                       "fullDescription": read("full_description.txt")}
    return out


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "read"
    tok = token()
    edit = call("POST", f"{API}/edits", tok, {})["id"]
    try:
        current = call("GET", f"{API}/edits/{edit}/listings", tok).get("listings", [])
        if mode == "read":
            for l in current:
                print(f"{l['language']:7} {l.get('title')!r} | {l.get('shortDescription')!r}")
            print(f"\n{len(current)} listings live")
            return
        have = {l["language"] for l in current}
        for lang, listing in local_listings().items():
            call("PUT", f"{API}/edits/{edit}/listings/{lang}", tok, listing)
            print(f"{lang:7} {'update' if lang in have else 'CREATE'}  {listing['title']}")
        call("POST", f"{API}/edits/{edit}:validate", tok)
        print("\nPlay validated the edit.")
        if mode == "commit":
            call("POST", f"{API}/edits/{edit}:commit", tok)
            edit = None
            print("Committed: listings sent to Google Play.")
    finally:
        if edit:
            call("DELETE", f"{API}/edits/{edit}", tok)


if __name__ == "__main__":
    main()
