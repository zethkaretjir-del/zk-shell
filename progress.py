"""
zk-shell Progress Module
Author: RianModss
"""

import sys
import time
import threading

class ProgressBar:
    def __init__(self, total, prefix='Progress:', suffix='Complete', length=30):
        self.total = total
        self.prefix = prefix
        self.suffix = suffix
        self.length = length
        self.current = 0
        self.running = False

    def start(self):
        self.running = True
        self._print(0)

    def update(self, current):
        self.current = current
        if self.running:
            self._print(current)

    def _print(self, current):
        percent = current / self.total
        filled = int(self.length * percent)
        bar = '█' * filled + '░' * (self.length - filled)
        sys.stdout.write(f'\r{self.prefix} |{bar}| {percent*100:.1f}% {self.suffix}')
        sys.stdout.flush()

    def finish(self):
        self.running = False
        self._print(self.total)
        print()

class Spinner:
    def __init__(self, message="Processing"):
        self.message = message
        self.running = False
        self.chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._animate)
        self.thread.daemon = True
        self.thread.start()

    def _animate(self):
        i = 0
        while self.running:
            sys.stdout.write(f'\r{self.chars[i]} {self.message}')
            sys.stdout.flush()
            i = (i + 1) % len(self.chars)
            time.sleep(0.1)

    def stop(self, final_msg="Done."):
        self.running = False
        if hasattr(self, 'thread'):
            self.thread.join(timeout=0.5)
        sys.stdout.write(f'\r✓ {final_msg}\n')
        sys.stdout.flush()
