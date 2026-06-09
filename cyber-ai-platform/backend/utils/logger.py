from datetime import datetime


def log_security_event(
    event_type,
    message
):

    timestamp = datetime.now()

    print(
        f"[{timestamp}] "
        f"{event_type}: "
        f"{message}"
    )