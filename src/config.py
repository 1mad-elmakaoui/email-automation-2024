import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass
class SMTPConfig:
    host: str
    port: int
    username: str
    password: str
    sender_name: str


def load_config() -> SMTPConfig:
    required = [
        "SMTP_HOST",
        "SMTP_PORT",
        "SMTP_USERNAME",
        "SMTP_PASSWORD",
        "SENDER_NAME",
    ]

    missing = [key for key in required if not os.getenv(key)]

    if missing:
        raise RuntimeError(
            "Missing environment variables: "
            + ", ".join(missing)
        )

    return SMTPConfig(
        host=os.environ["SMTP_HOST"],
        port=int(os.environ["SMTP_PORT"]),
        username=os.environ["SMTP_USERNAME"],
        password=os.environ["SMTP_PASSWORD"],
        sender_name=os.environ["SENDER_NAME"],
    )