import requests

from config import (
    API_BASE_URL,
    DEVICE_ID,
    DEVICE_TOKEN
)

from hdd_service import get_hdd_status


def send_heartbeat():

    url = (
        f"{API_BASE_URL}/devices/"
        f"{DEVICE_ID}/heartbeat"
    )

    headers = {
        "X-Device-Token": DEVICE_TOKEN
    }

    payload = get_hdd_status()

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        print("[SUCCESS] Heartbeat sent")

        print(
            "HDD Available:",
            payload["hdd_available"]
        )

        print(
            "Free Storage:",
            round(
                payload["hdd_free_bytes"] / 1024**3,
                2
            ),
            "GiB"
        )

    except requests.RequestException as e:
        print("[ERROR] Heartbeat failed:", e)