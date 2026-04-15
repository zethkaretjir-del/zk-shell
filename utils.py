"""
zk-shell Utils Module
Author: RianModss
"""

import socket
import subprocess
import requests  # Pastikan sudah terinstal

def check_internet(host="8.8.8.8", port=53, timeout=2):
    """Cek koneksi internet."""
    try:
        socket.setdefaulttimeout(timeout)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
        return True
    except socket.error:
        return False

def get_public_ip():
    """Dapatkan IP publik."""
    try:
        response = requests.get("https://api.ipify.org", timeout=5)
        return response.text.strip()
    except:
        return None

def get_local_ip():
    """Dapatkan IP lokal di jaringan WiFi."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def run_command(command, capture_output=True, timeout=None):
    """Menjalankan perintah shell dan mengembalikan hasilnya."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=capture_output,
            text=True,
            timeout=timeout
        )
        return result.stdout.strip() if result.returncode == 0 else result.stderr.strip()
    except subprocess.TimeoutExpired:
        return "Error: Command timeout."
    except Exception as e:
        return f"Error: {str(e)}"
