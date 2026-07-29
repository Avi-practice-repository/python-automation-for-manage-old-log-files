import yaml

from log_manager import manage_logs
from report import create_report


# Read settings from config.yml
with open("config.yml", "r") as file:
    config = yaml.safe_load(file)


final_result = {
    "scanned": 0,
    "compressed": 0,
    "deleted": 0
}


# Process every log directory
for log_folder in config["log_directories"]:
    result = manage_logs(
        log_folder,
        config["archive_directory"],
        config["compress_after_days"],
        config["delete_after_days"]
    )

    final_result["scanned"] += result["scanned"]
    final_result["compressed"] += result["compressed"]
    final_result["deleted"] += result["deleted"]


# Create cleanup report
create_report(
    final_result,
    config["report_directory"]
)
