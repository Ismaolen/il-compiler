import inspect
import os

# To run console with colored output: Run => Edit Configuration => ✓ emulate terminal in output console
# https://github.com/intellij-rust/intellij-rust/issues/9053#:~:text=partial%20solution/workaround
import inspect
import os

def print_status(message, status):
    frame = inspect.currentframe().f_back
    file_path = frame.f_code.co_filename
    folder_name = os.path.basename(os.path.dirname(file_path))
    file_name = os.path.basename(file_path)
    function_name = frame.f_code.co_name

    # Umwandeln des Funktionsnamens von snake_case zu Title Case
    function_name_readable = ' '.join(word.capitalize() for word in function_name.split('_'))

    line_number = frame.f_lineno

    CYAN = '\033[96m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'
    YELLOW = '\033[93m'

    if isinstance(status, Exception):
        status_message = f"{RED}✗ Error: {type(status).__name__} - {str(status)}{RESET}"
    else:
        status_message = f"{GREEN}✓ Status Okay{RESET}" if status else f"{RED}✗ Status Not Okay{RESET}"

    print(f"\n{YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RESET}")
    print(f"{MAGENTA}┌───[File: {CYAN}{folder_name}/{file_name}{MAGENTA}]{RESET}")
    print(f"{MAGENTA}├── {BOLD}Function:{RESET} {function_name_readable}")
    print(f"{MAGENTA}├── {BOLD}Line:{RESET} {line_number}")
    print(f"{MAGENTA}├── {BOLD}Message:{RESET} {message}")
    print(f"{MAGENTA}└── {status_message}")
    print(f"{YELLOW}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RESET}\n")

    if isinstance(status, Exception):
        raise status







