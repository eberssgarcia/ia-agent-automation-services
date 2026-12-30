import os
import smtplib
import ssl
from email.message import EmailMessage

from generate_report import OUTPUT


def send(values, directory=OUTPUT):
    required = ("SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD", "SMTP_FROM", "SMTP_TO")
    missing = [name for name in required if not values.get(name)]
    if missing:
        raise SystemExit("Faltan Secrets de correo: " + ", ".join(missing))
    message = EmailMessage()
    message["Subject"] = (directory / "subject.txt").read_text()
    message["From"] = values["SMTP_FROM"]
    message["To"] = values["SMTP_TO"]
    message.set_content((directory / "email.html").read_text(), subtype="html")
    with smtplib.SMTP(values["SMTP_HOST"], int(values.get("SMTP_PORT") or 587), timeout=20) as smtp:
        smtp.starttls(context=ssl.create_default_context())
        smtp.login(values["SMTP_USER"], values["SMTP_PASSWORD"])
        smtp.send_message(message)


if __name__ == "__main__":
    try:
        send(os.environ)
    except (OSError, ValueError, KeyError):
        raise SystemExit("Error SMTP. Revise Secrets y STARTTLS") from None
