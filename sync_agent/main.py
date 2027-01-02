import time
from datetime import datetime

from config import HEARTBEAT_INTERVAL
from heartbeat import send_heartbeat


def main():

    print("=" * 45)
    print("HybridNAS Windows Sync Agent")
    print("=" * 45)

    print("Agent started successfully")
    print("Heartbeat interval:", HEARTBEAT_INTERVAL)

    try:
        while True:

            print("\n", datetime.now())

            send_heartbeat()

            time.sleep(HEARTBEAT_INTERVAL)

    except KeyboardInterrupt:
        print("\nSync agent stopped")


if __name__ == "__main__":
    main()