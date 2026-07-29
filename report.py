import os
from datetime import datetime


def create_report(result, report_folder):
    os.makedirs(report_folder, exist_ok=True)

    file_name = "report_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".txt"
    report_path = os.path.join(report_folder, file_name)

    report = (
        "AUTOLOG GUARDIAN REPORT\n"
        "-----------------------\n"
        f"Date: {datetime.now()}\n"
        f"Files scanned: {result['scanned']}\n"
        f"Files compressed: {result['compressed']}\n"
        f"Archives deleted: {result['deleted']}\n"
    )

    with open(report_path, "w") as file:
        file.write(report)

    print(report)
    print("Report saved:", report_path)
