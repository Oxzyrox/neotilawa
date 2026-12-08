# mimi is a nice cat
# github : https://github.com/MohssineX
# Copyright (C) 2026 Mohssine <https://github.com/MohssineX>
# SPDX-License-Identifier: GPL-3.0-only

# downloader.py

import os
import config as cfg
import urllib.request
from config import COLOR_YELLOW, COLOR_GREEN, COLOR_RESET

def progress(total, chunk, downloaded):
    downloaded += len(chunk)

    nisba = min(downloaded * 100 / total, 100) if total > 0 else 0

    bar_length = 20
    filled = int(bar_length * nisba / 100)

    bar = "#" * filled + "-" * (bar_length - filled)

    print(
        f"\r\033[K[{bar}] {nisba:.1f}% "
        f"[{downloaded / 1000/1000:.2f}/"
        f"{total / 1000/1000:.2f}] MB"
        if total > 0 else
        f"\r\033[K[{bar}] {downloaded / 1000/1000:.2f} MB",
        end="",
        flush=True
    )

    return downloaded

def download_surah(url, reciter, Nsurahint):
    file_path = os.path.join(os.getcwd(), f"TilawaPlayerR{reciter}S{Nsurahint}.mp3")

    temp_path = file_path + ".part"

    print("An audio file is being downloaded...")
    print("")
    print("")

    with urllib.request.urlopen(f"{url}{Nsurahint}.mp3", timeout=cfg.timeoutCfg) as response:

        total = int(response.headers.get("Content-Length", 0))
        downloaded = 0

        with open(temp_path, "wb") as file:
            while True:
                chunk = response.read(cfg.chunkDownload)

                if not chunk:
                    break
                file.write(chunk)

                downloaded = progress(total, chunk, downloaded)
    os.replace(temp_path, file_path)
    print("")
    print(f"{COLOR_YELLOW}A file was downloaded to {file_path}{COLOR_RESET}")
    print("")
    print(f"{COLOR_YELLOW}Thank you for using TilawaPlayer!{COLOR_RESET}")
    print("")

    user_action = input(f"{COLOR_GREEN}Type 'r' to restart or 'q' to quit : {COLOR_RESET}")
    return user_action
