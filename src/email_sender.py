import logging
import smtplib

from email.message import EmailMessage

from .config import SMTPConfig


logger = logging.getLogger(__name__)


class EmailSender:

    def __init__(self, config: SMTPConfig):

        self.config = config

    def send(
        self,
        recipient: str,
        subject: str,
        body: str,
        dry_run: bool = False,
    ) -> bool:

        # Testing mode
        if dry_run:

            logger.info(
                "[DRY RUN] Email prepared for %s | "
                "Subject: %s",
                recipient,
                subject,
            )

            return True

        message = EmailMessage()

        message["From"] = (
            f"{self.config.sender_name} "
            f"<{self.config.username}>"
        )

        message["To"] = recipient
        message["Subject"] = subject

        message.set_content(body)

        try:

            with smtplib.SMTP(
                self.config.host,
                self.config.port,
                timeout=30,
            ) as smtp:

                # Secure SMTP connection
                smtp.starttls()

                # Authenticate
                smtp.login(
                    self.config.username,
                    self.config.password,
                )

                # Send message
                smtp.send_message(message)

            logger.info(
                "Email sent successfully to %s",
                recipient,
            )

            return True

        except (
            smtplib.SMTPException,
            OSError,
        ) as exc:

            logger.exception(
                "Failed to send email to %s: %s",
                recipient,
                exc,
            )

            return False