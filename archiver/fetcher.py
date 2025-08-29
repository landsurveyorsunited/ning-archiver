import time
from .config import BASE_URL, HEADERS, PAGE_SIZE, SLEEP_TIME
from .utils import request_with_retry

def fetch_all(endpoint):
    results, params = [], {"count": PAGE_SIZE}
    while True:
        r = request_with_retry(f"{BASE_URL}/{endpoint}", HEADERS, params=params)
        data = r.json()
        results.extend(data.get("entry", []))
        if "next" in data:
            params["anchor"] = data["next"]
            time.sleep(SLEEP_TIME)
        else:
            break
    return results
