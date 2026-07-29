import os
import gzip
import shutil
import time


def manage_logs(log_folder, archive_folder, compress_days, delete_days):
    os.makedirs(archive_folder, exist_ok=True)

    result = {
        "scanned": 0,
        "compressed": 0,
        "deleted": 0
    }

    # Compress old log files
    for file_name in os.listdir(log_folder):
        file_path = os.path.join(log_folder, file_name)

        if not file_name.endswith(".log"):
            continue

        if not os.path.isfile(file_path):
            continue

        result["scanned"] += 1

        age_seconds = time.time() - os.path.getmtime(file_path)
        age_days = age_seconds / 86400

        if age_days >= compress_days:
            archive_path = os.path.join(
                archive_folder,
                file_name + ".gz"
            )

            with open(file_path, "rb") as source:
                with gzip.open(archive_path, "wb") as destination:
                    shutil.copyfileobj(source, destination)

            os.remove(file_path)
            result["compressed"] += 1

    # Delete expired archive files
    for file_name in os.listdir(archive_folder):
        file_path = os.path.join(archive_folder, file_name)

        if not file_name.endswith(".gz"):
            continue

        age_seconds = time.time() - os.path.getmtime(file_path)
        age_days = age_seconds / 86400

        if age_days >= delete_days:
            os.remove(file_path)
            result["deleted"] += 1

    return result
