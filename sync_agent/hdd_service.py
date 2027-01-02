import os
import shutil

from config import HDD_PATH


def get_hdd_status():

    try:
        if not os.path.isdir(HDD_PATH):
            raise OSError("Storage folder unavailable")

        total, used, free = shutil.disk_usage(HDD_PATH)

        return {
            "hdd_available": True,
            "hdd_total_bytes": total,
            "hdd_free_bytes": free
        }

    except OSError:
        return {
            "hdd_available": False,
            "hdd_total_bytes": 0,
            "hdd_free_bytes": 0
        }