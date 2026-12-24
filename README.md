# ZoomIn
High Level Overview: ZoomIn is a tkinter window that stays active anywhere on your computer and allows you to highlight a word then press Cmd+Shift+K to get the definition, pronunciation, synonyms, translation, and best of all, a context aware X-Ray, inspired by the feature on a Kindle E-Reader, that gives you a summary of a word in context of the document, all in one concise window that you can drag around and customize.

## Note: 

This project will only work on macOS computers with Apple Silicon chips

## Demo Video:

https://youtu.be/kptlQApT-6g

## File Structure

keys.py --> Gets keyboard input from user and does onHotkey when the hotkey is pressed.

defi.py --> Uses either the local dictionary file or a free API to get the definition, pronunciation, and synonyms.

wiki.py --> Uses the *wikipedia* api to get the short wikipedia summary of the word.

xray.py --> Runs custom AppleScript to get the exact document or website a user is on and uses it as context to feed into the Hack Club AI API to get a detailed, contextual, summary of the word in context of the document.

window.py --> Makes and sets up all the tkinter widgets and does the translation in this file rather than in a separate file.

sendToWindow.py --> Nothing special, manages recent words and sends all the gathered info from defi.py and wiki.py and xray.py to window.py

## Features

- Context aware X-Ray: Gets information from the PDF you are reading on Preview or website you are reading and sorts through the relevant pages to give you the meaning of that term in context, like on a Kindle

- Offline and Online dictionary: Use ZoomIn wherever you go, even if you are on a flight with no internet since ZoomIn has an offline dictionary mode


- Wikipedia Summary: Gets a quick TL;DR of a whole long wikipedia page and spits it out for you as an easily digestible little chunk of text


- Translation: Translates to 7 different languages which can be useful when you are reading something in a language you are not very confident with


- Persistent Settings: You can change the settings of the app in the settings menu and it will carry with you


- Open Recent Word: Tap on the "ZoomIn Running" pill to view the ZoomIn for the most recent word


- Backend hosted on vercel at: https://xrayapi-two.vercel.app


## Setup

## Note:

If ZoomIn crashes initially (Option 1 and 2) , please just run it once more, it will work.

### Option 1 (Package):

- Download the latest package from releases on GitHub

- Run the .dmg

- Run this command to allow ZoomIn to open

```bash
xattr -cr /Applications/ZoomIn.app
```

- Run ZoomIn by double clicking it in the Applications folder of your Mac like so:

https://github.com/user-attachments/assets/941acda7-0b0d-41b8-b791-b1924139f126

- Grant permissions for ZoomIn in System Settings / Privacy and Security / Accessibility and System Settings / Privacy and Security / Input Monitoring and System Settings / Privacy and Security / System & App Protection Override

- Allow prompts when prompted by ZoomIn

- ZoomIn will prompt you to turn on System Settings/Privacy and Security/Input Monitoring but not System Settings/Privacy and Security/Accessibility so this must be turned on manually. If it does not prompt you to turn on Input Monitoring, turn that on as well. You have to turn on System & App Protection Override manually as well.

- For System & App Protection Override, press Override then press OK for everything. If you do not see System & App Protection Override but are able to turn on Accessibility do not fret! Different macOS versions differ here.



### Option 2 (Fallback):

If you unfortunately have to do this option: 

- Download the code from GitHub from the "Code" button

- Install required dependencies in requirements.txt through starting a venv

```bash 
python3 -m venv venv
source venv/bin/activate
```

- Then download dependencies as so:

```bash
pip install -r requirements.txt
```
 
- Finally, run keys.py (python3 keys.py) to see ZoomIn work!

- Full Command:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 keys.py
```
Turn on all the permissions as detailed in the previous step but for the IDE or Terminal and Python

- For System & App Protection Override, press Override then press OK for everything.
### Setup Help Video: 

https://youtu.be/hUENuoA4mTE

## Contributions

I welcome contributions!

### Steps:

- Fork the repo
- Create a new branch for your changes
- Make your changes (like Windows support) and test locally by running keys.py
- Commit and push your branch
- Open a PR and write what you changed


AI Disclosure:

Firstly, I used Gemini in chat to discuss if this project was feasible or not before I started. I used Gemini chat to find me links to documentation or good youtube video resources to learn things I did not know. Finally, near the end, I used Antigravity to make the whole landing page since it is not really part of my core project and I did not want to spend time on that, and give me the command in the terminal for PyInstaller. The code is all made by me. I used to have a landing page but I later removed it and instructed the reviewer to just download the package from GitHub since I was afraid the AI nature of my landing page could possibly degrade my actual project. Also, I described how I wanted a font to look like by describing the thickness, curvature or rigidity of the strokes, and how formal and professional I want it to be and AI gave me the name of the font I can put into google fonts.


