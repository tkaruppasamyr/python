import requests
from requests.exceptions import RequestException, ConnectionError, Timeout
from typing import Optional

TOR_PROXY = 'socks5h://127.0.0.1:9050'
CHECK_URL = 'https://check.torproject.org/api/ip'

def Ping() -> Optional[dict]:
    """Verify if the current session is routed through the Tor network."""
    session = requests.Session()
    session.proxies = {
        'http': TOR_PROXY,
        'https': TOR_PROXY
    }

    try:
        response = session.get(CHECK_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except (ConnectionError, Timeout):
        print("[!] Unable to connect to Tor. Is the service running?")
    except RequestException as e:
        print(f"[!] Request failed: {e}")
    return None


def main() -> None:
    print("Ping Tor Connection...")
    result = Ping()

    if result:
        if result.get("IsTor"):
            print(f"Connected through Tor. IP: {result.get('IP')}")
        else:
            print(f"⚠ Not using Tor. IP: {result.get('IP')}")
    else:
        print("❌ Could not verify Tor connection.")


if __name__ == "__main__":
    main()
