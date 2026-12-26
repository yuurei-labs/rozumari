class Logger:
    COLOR_RESET = "\033[0m"
    COLOR_SPAN = "\033[94m"
    COLOR_INFO = "\033[97m"
    COLOR_WARN = "\33[93m"
    COLOR_ERROR = "\033[91m"
    COLOR_DEBUG = "\033[90m"

    def __init__(self, span: str = "Prog") -> None:
        super().__init__()
        self._span = span

    def _log(self, msg: str, color: str) -> None:
        span_part = f"{self.COLOR_SPAN}[{self._span}]{self.COLOR_RESET}"
        msg_part = f"{color}{msg}{self.COLOR_RESET}"
        print(f"{span_part} {msg_part}")

    def info(self, msg: str) -> None:
        self._log(msg, self.COLOR_INFO)

    def warning(self, msg: str) -> None:
        self._log(msg, self.COLOR_WARN)

    def error(self, msg: str) -> None:
        self._log(msg, self.COLOR_ERROR)

    def debug(self, msg: str) -> None:
        self._log(msg, self.COLOR_DEBUG)
