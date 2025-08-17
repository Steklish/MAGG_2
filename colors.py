# ANSI Color codes for terminal output


class Colors:
    # Basic colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Bright colors
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Text styles
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"

    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    # Reset
    RESET = "\033[0m"

    @staticmethod
    def format(text: str, *styles: str) -> str:
        """Combine multiple styles and wrap text"""
        return "".join(styles) + text + Colors.RESET


# Message type colors
DEBUG_COLOR = Colors.BG_YELLOW + Colors.BLACK
INFO_COLOR = Colors.BRIGHT_BLUE
SUCCESS_COLOR = Colors.BRIGHT_GREEN
WARNING_COLOR = Colors.BRIGHT_YELLOW
ERROR_COLOR = Colors.BRIGHT_RED
HEADER_COLOR = Colors.BOLD + Colors.MAGENTA
ENTITY_COLOR = Colors.CYAN
TIME_COLOR = Colors.DIM + Colors.BRIGHT_WHITE
