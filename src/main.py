import argparse
import logging

from pathlib import Path

from .config import load_config
from .data_parser import load_recipients
from .email_sender import EmailSender
from .template_engine import TemplateEngine


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR
    / "data"
    / "recipients.csv"
)

TEMPLATE_DIR = (
    BASE_DIR
    / "templates"
)

LOG_DIR = (
    BASE_DIR
    / "logs"
)


def configure_logging():

    LOG_DIR.mkdir(
        exist_ok=True
    )

    logging.basicConfig(

        level=logging.INFO,

        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(message)s"
        ),

        handlers=[

            logging.FileHandler(
                LOG_DIR
                / "email_automation.log",
                encoding="utf-8",
            ),

            logging.StreamHandler(),
        ],
    )


def build_subject(
    template_name: str
) -> str:

    subjects = {

        "reminder":
            "Internal Reminder",

        "announcement":
            "Internal Announcement",
    }

    return subjects.get(
        template_name,
        "Internal Communication",
    )


def run(dry_run: bool = False):

    configure_logging()

    logger = logging.getLogger(__name__)

    logger.info(
        "Starting email automation workflow"
    )

    # Load recipient data
    recipients = load_recipients(
        str(DATA_FILE)
    )

    # Load SMTP configuration
    config = load_config()

    # Initialize template engine
    engine = TemplateEngine(
        str(TEMPLATE_DIR)
    )

    # Initialize email sender
    sender = EmailSender(config)

    successful = 0
    failed = 0

    # Process every recipient
    for _, row in recipients.iterrows():

        context = {

            "name": row["name"],

            "department":
                row["department"],

            "deadline":
                row["deadline"],

            "sender_name":
                config.sender_name,
        }

        try:

            # Generate personalized email
            body = engine.render(
                row["template"],
                context,
            )

            # Generate subject
            subject = build_subject(
                row["template"]
            )

            # Send email
            result = sender.send(

                recipient=row["email"],

                subject=subject,

                body=body,

                dry_run=dry_run,
            )

            if result:
                successful += 1
            else:
                failed += 1

        except Exception as exc:

            failed += 1

            logger.exception(
                "Could not process %s: %s",
                row["email"],
                exc,
            )

    logger.info(
        "Workflow completed | "
        "total=%d | successful=%d | failed=%d",
        len(recipients),
        successful,
        failed,
    )


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description=(
            "Automated internal "
            "email communication system"
        )
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help=(
            "Prepare emails without "
            "actually sending them"
        ),
    )

    args = parser.parse_args()

    run(
        dry_run=args.dry_run
    )