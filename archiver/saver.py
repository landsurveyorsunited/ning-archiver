import os, json, urllib.request
from .config import ARCHIVE_DIR, MEDIA_DIR

os.makedirs(ARCHIVE_DIR, exist_ok=True)
os.makedirs(MEDIA_DIR, exist_ok=True)

def save_json(name, data):
    path = os.path.join(ARCHIVE_DIR, f"{name}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path

def download_file(url):
    filename = os.path.join(MEDIA_DIR, os.path.basename(url.split("?")[0]))
    try:
        urllib.request.urlretrieve(url, filename)
        return filename
    except Exception as e:
        print(f"⚠️ Failed to download {url}: {e}")
        return None
