from pynput import keyboard
from pynput.keyboard import Controller
import pyperclip
import time
import sendToWindow
import window

key = Controller()
def onHotKey():
    initialWord = pyperclip.paste()
    #key.release(keyboard.Key.shift)
    pyperclip.copy("")
    time.sleep(0.1)
    if pyperclip.paste() == "":
        return
    with key.pressed(keyboard.Key.cmd):
        key.press('c')
        key.release('c')
    time.sleep(0.1)
    word = pyperclip.paste()
    if not word.strip():
        return
    word = word.strip(".,!?;:\"'()[]“”‘’").lower()
    pyperclip.copy(initialWord)
    print(word)
    sendToWindow.sendToWindow(word)
    
hotkey = keyboard.GlobalHotKeys({
    '<ctrl>+<shift>+k': onHotKey,
    '<cmd>+<shift>+k': onHotKey,
})
hotkey.start()
window.defaultWindow()
window.window.mainloop() 