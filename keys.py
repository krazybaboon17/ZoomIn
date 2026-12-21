from pynput import keyboard
from pynput.keyboard import Controller
import pyperclip
import time

import threading
import multiprocessing
key = Controller()
def onHotKey():
    initialWord = pyperclip.paste()
    
    pyperclip.copy("")
    key.release(keyboard.Key.shift)
    key.release(keyboard.Key.shift_r)
    key.release(keyboard.Key.cmd)
    key.release(keyboard.Key.cmd_r)
    time.sleep(0.05)
    
    with key.pressed(keyboard.Key.cmd):
        key.press('c')
        key.release('c')
    time.sleep(0.1)
    word = pyperclip.paste()
    pyperclip.copy(initialWord)
    if not word.strip():
        return
    word = word.strip(".,!?;:\"'()[]“”‘’").lower()
    print(word)
    import sendToWindow
    import window
    threading.Thread(target = sendToWindow.sendToWindow, args = (word,window.online.get()), daemon = True).start()
if __name__ == "__main__":
    multiprocessing.freeze_support()
    
    hotkey = keyboard.GlobalHotKeys({
        '<ctrl>+<shift>+k': onHotKey,
        '<cmd>+<shift>+k': onHotKey,
    })
    hotkey.start()
    time.sleep(0.5)
    import window
    window.defaultWindow()
    def askAx():
        from ApplicationServices import AXIsProcessTrustedWithOptions, kAXTrustedCheckOptionPrompt
        AXIsProcessTrustedWithOptions({kAXTrustedCheckOptionPrompt: True})
    window.window.after(600, askAx)
    window.window.mainloop() 
