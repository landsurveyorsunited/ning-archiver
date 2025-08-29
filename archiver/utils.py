import time
import requests

def request_with_retry(url, headers, params=None, max_retries=5, backoff=2):
    for attempt in range(max_retries):
        try:
            r = requests.get(url, headers=headers, params=params, timeout=30)
            r.raise_for_status()
            return r
        except Exception as e:
            wait = backoff ** attempt
            print(f"⚠️ API request failed (attempt {attempt+1}): {e}. Retrying in {wait}s...")
            time.sleep(wait)
    raise RuntimeError(f"❌ Failed after {max_retries} attempts: {url}")
