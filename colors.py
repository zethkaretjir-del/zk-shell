"""
zk-shell Colors Module
Author: RianModss
"""

import os

# Deteksi dukungan warna (Termux kadang perlu "dipaksa")
def _supports_color():
    if os.name == 'nt':
        return True  # Windows (cmd/powershell)
    if 'TERM' in os.environ:
        if os.environ['TERM'] == 'dumb':
            return False
    return True

COLOR_SUPPORT = _supports_color()

# Kode warna ANSI
if COLOR_SUPPORT:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
else:
    RED = GREEN = YELLOW = BLUE = MAGENTA = CYAN = WHITE = RESET = BOLD = ''

def print_success(msg):
    print(f"{GREEN}[✓] {msg}{RESET}")

def print_error(msg):
    print(f"{RED}[✗] {msg}{RESET}")

def print_warning(msg):
    print(f"{YELLOW}[!] {msg}{RESET}")

def print_info(msg):
    print(f"{BLUE}[*] {msg}{RESET}")
