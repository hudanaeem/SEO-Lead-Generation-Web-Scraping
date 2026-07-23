from datetime import datetime


def get_timestamp():
    """
    Returns current date and time.
    """

    return datetime.now().strftime("%Y%m%d_%H%M%S")