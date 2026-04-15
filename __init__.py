"""
ZK-Shell - The Ultimate Termux Scripting Framework
Author: RianModss (Zeth Karetji)
Version: 0.1.0
"""

# Colors Module
from .colors import (
    print_success,
    print_error,
    print_warning,
    print_info,
    RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, WHITE, RESET, BOLD,
    COLOR_SUPPORT
)

# Utils Module
from .utils import (
    check_internet,
    get_public_ip,
    get_local_ip,
    run_command
)

# Progress Module
from .progress import (
    ProgressBar,
    Spinner
)

# Termux Module
from .termux import (
    get_battery,
    get_storage,
    vibrate,
    get_clipboard,
    set_clipboard,
    toast,
    notify,
    dialog_confirm,
    dialog_text,
    take_photo,
    record_audio,
    play_audio,
    send_sms,
    call,
    get_contacts,
    get_sensor
)

__version__ = "0.1.0"
__author__ = "RianModss (Zeth Karetji)"
