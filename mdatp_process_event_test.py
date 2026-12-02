#!/usr/bin/env python3

from datetime import datetime, timezone
import os
import platform
import socket
import sys


def main() -> None:
    print("MDE_PYTHON_PROCESS_EVENT_TEST")
    print(f"timestamp_utc={datetime.now(timezone.utc).isoformat()}")
    print(f"hostname={socket.gethostname()}")
    print(f"user_id={os.getuid()}")
    print(f"process_id={os.getpid()}")
    print(f"python={sys.version.split()[0]}")
    print(f"platform={platform.platform()}")


if __name__ == "__main__":
    main()
