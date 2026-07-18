import datetime


class Logger:
    """Logger class for recording system events to a log file."""

    def log_event(self, message):
        """
        Log a message with a timestamp to 'log.txt'.

        Args:
            message (str): The event message to log.
        """
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("log.txt", "a") as file:
            file.write(f"[{timestamp}] {message}\n")