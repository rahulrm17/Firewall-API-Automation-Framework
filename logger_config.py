import logging
from pathlib import Path

project_dir = Path(__file__).resolve().parent

reports_dir = project_dir / "reports"
reports_dir.mkdir(exist_ok=True)

logger = logging.getLogger("firewall_api")
logger.setLevel(logging.INFO)

if not logger.handlers:

    file_handler = logging.FileHandler(
        reports_dir / "execution.log",
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)