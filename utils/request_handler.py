import requests

def send_request(url, params=None):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (VulnScanner)"
        }

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=5
        )

        return response

    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Request failed: {e}")
        return None