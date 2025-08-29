import os, json
from .fetcher import fetch_all
from .saver import save_json, download_file

CHECKPOINT_FILE = "archive/checkpoints.json"

ENDPOINTS = {
    "users": "User/recent",
    "blogs": "BlogPost/recent",
    "articles": "Article/recent",
    "discussions": "Discussion/recent",
    "comments": "Comment/recent",
    "events": "Event/recent",
    "groups": "Group/recent",
    "photos": "Photo/recent",
    "messages": "Message/archive"
}

MEDIA_FIELDS = ["imageUrl", "iconUrl", "coverPhotoUrl"]

def load_checkpoints():
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, "r") as f:
            return json.load(f)
    return {}

def save_checkpoint(checkpoints):
    with open(CHECKPOINT_FILE, "w") as f:
        json.dump(checkpoints, f, indent=2)

def archive():
    checkpoints = load_checkpoints()
    for name, endpoint in ENDPOINTS.items():
        if checkpoints.get(name) == "done":
            print(f"⏭ Skipping {name}, already archived.")
            continue

        print(f"📥 Fetching {name}...")
        data = fetch_all(endpoint)
        save_json(name, data)
        print(f"✅ Saved {len(data)} {name}.")

        for entry in data:
            for field in MEDIA_FIELDS:
                if field in entry and entry[field]:
                    download_file(entry[field])

        checkpoints[name] = "done"
        save_checkpoint(checkpoints)
        print(f"📌 Checkpoint saved for {name}.")
