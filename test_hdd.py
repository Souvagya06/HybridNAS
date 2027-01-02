import os
import shutil

HDD_PATH = "D:\\"

if os.path.isdir(HDD_PATH):

    total, used, free = shutil.disk_usage(HDD_PATH)

    print("HDD DETECTED SUCCESSFULLY")
    print("Drive:", HDD_PATH)

    print(f"Total Storage: {total / 1024**3:.2f} GiB")
    print(f"Used Storage: {used / 1024**3:.2f} GiB")
    print(f"Free Storage: {free / 1024**3:.2f} GiB")

    print("\nTotal Bytes:", total)
    print("Free Bytes:", free)

else:
    print("HDD NOT AVAILABLE")