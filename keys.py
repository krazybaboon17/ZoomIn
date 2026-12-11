from pynput import keyboard
from pynput.keyboard import Controller
import keyboard as ke
import pyperclip
import time

key = Controller()
def onHotKey():
    with key.pressed(keyboard.Key.cmd):
        key.press('c')
        key.release('c')
    time.sleep(0.1)
    word = pyperclip.paste()
    print(word)
hotkey = keyboard.GlobalHotKeys({
    '<ctrl>+<shift>+k': onHotKey,
    '<cmd>+<shift>+k': onHotKey,
})
hotkey.start()
hotkey.join()
    