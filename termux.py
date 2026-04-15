"""
zk-shell Termux Module - Wrapper untuk Termux:API
Author: RianModss
"""

import subprocess
import json
from .colors import print_error

def _call_termux_api(command, args=None):
    """Fungsi internal untuk memanggil termux-api."""
    cmd = ["termux-" + command]
    if args:
        if isinstance(args, list):
            cmd.extend(args)
        else:
            cmd.append(str(args))
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            return result.stdout.strip()
        else:
            return None
    except FileNotFoundError:
        print_error("Termux:API tidak terinstal. Install dari F-Droid.")
        return None

# ========== SISTEM ==========
def get_battery():
    """Mendapatkan persentase baterai."""
    output = _call_termux_api("battery-status")
    if output:
        try:
            data = json.loads(output)
            return data.get("percentage", -1)
        except:
            pass
    return -1

def get_storage():
    """Mendapatkan info penyimpanan (total, used, free)."""
    output = _call_termux_api("storage-get")
    if output:
        try:
            data = json.loads(output)
            return data
        except:
            pass
    return None

def vibrate(duration=500):
    """Menggetarkan HP selama duration milidetik."""
    _call_termux_api("vibrate", ["-d", str(duration)])
    return True

def get_clipboard():
    """Mendapatkan teks dari clipboard."""
    return _call_termux_api("clipboard-get")

def set_clipboard(text):
    """Mengatur teks ke clipboard."""
    _call_termux_api("clipboard-set", [text])
    return True

# ========== UI ==========
def toast(text, short=True):
    """Menampilkan toast message."""
    duration = "short" if short else "long"
    _call_termux_api("toast", ["-d", duration, text])
    return True

def notify(title, body="", sound=True, vibrate_pattern=None):
    """Menampilkan notifikasi Android."""
    cmd = ["-t", title, "-c", body]
    if sound:
        cmd.append("--sound")
    if vibrate_pattern:
        cmd.extend(["--vibrate", vibrate_pattern])
    _call_termux_api("notification", cmd)
    return True

def dialog_confirm(title, message="", positive="OK", negative="Batal"):
    """Menampilkan dialog konfirmasi. Return True jika OK."""
    output = _call_termux_api("dialog-confirm", ["-t", title, "-m", message, "-p", positive, "-n", negative])
    return output == "yes"

def dialog_text(title, message="", default=""):
    """Menampilkan dialog input teks."""
    return _call_termux_api("dialog-text", ["-t", title, "-m", message, "-i", default])

# ========== MEDIA ==========
def take_photo(output_file="photo.jpg", camera="back"):
    """Mengambil foto dari kamera."""
    _call_termux_api("camera-photo", ["-c", camera, output_file])
    return output_file

def record_audio(output_file="record.mp3", duration=5):
    """Merekam audio."""
    _call_termux_api("mic-record", ["-f", output_file, "-l", str(duration)])
    return output_file

def play_audio(filepath):
    """Memutar file audio."""
    _call_termux_api("media-player", ["play", filepath])
    return True

# ========== TELEPONI ==========
def send_sms(number, message):
    """Mengirim SMS."""
    _call_termux_api("sms-send", ["-n", number, message])
    return True

def call(number):
    """Melakukan panggilan telepon."""
    _call_termux_api("telephony-call", [number])
    return True

def get_contacts():
    """Mendapatkan daftar kontak."""
    output = _call_termux_api("contact-list")
    if output:
        try:
            return json.loads(output)
        except:
            pass
    return []

# ========== SENSOR ==========
def get_sensor(sensor_name):
    """Mendapatkan data dari sensor tertentu (accelerometer, gyroscope, light, dll)."""
    output = _call_termux_api("sensor", ["-s", sensor_name, "-n", "1"])
    if output:
        try:
            return json.loads(output)
        except:
            pass
    return None
