import os
import signal
import threading


from utile.logging.logging_config import setup_logging,get_logger

logger = get_logger("main")


class ShutdownException(Exception):
    """Custom exception to indicate a shutdown request."""
    pass

class ShutdownSignalHandler:
    def __init__(self):
        self.shutdown_event = threading.Event()

    def init_signal_handlers(self):
            signal.signal(signal.SIGINT, self.shutdown)
            signal.signal(signal.SIGTERM, self.shutdown)
            if hasattr(signal, 'SIGHUP'):
                signal.signal(signal.SIGHUP, self.shutdown)

    def handle_shutdown_signal(self, signum, frame):
        logger.info("Shutdown signal %s received. Stopping the application...", signum)
        self.shutdown_event.set()

    def shutdown(self, signum=None, frame=None):
        logger.info("Shutdown signal %s received. Stopping the application...", signum)

        if self.shutdown_event.is_set():
            logger.warning("Second signal %s received. Forcing exit.", signum)
            os._exit(130)  # Force exit with status code 130 (SIGINT)
        logger.info("Shutdown signal %s received. Stopping the application...", signum)
        self.shutdown_event.set()

    def wait_for_shutdown(self,timeout=None) -> bool:
        return self.shutdown_event.wait(timeout)

    def request_shutdown(self,reason: str = "Shutdown requested") -> None:
        logger.info("Shutdown requested: %s", reason)
        self.shutdown_event.set()


    def is_shutting_down(self) -> bool:
        return self.shutdown_event.is_set()


shutdown_handler = ShutdownSignalHandler()