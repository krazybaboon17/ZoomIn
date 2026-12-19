import tkinter as tk
from tkinter import ttk
window = None
xRayWindow = None
wikiWindow = None
import sendToWindow
import pyperclip
from googletrans import Translator
window = tk.Tk()
window.overrideredirect(False)
window.overrideredirect(True)
window.withdraw()
window.attributes("-topmost", True)
lastPos = None
c1 = "black"
c2 = "white"
offon = tk.StringVar(value="on")

online = tk.BooleanVar(value = False)
defLang = "Spanish"
def forceTopLayer(win):
    if not win.winfo_exists():
        return
    win.attributes("-topmost", True)
    win.lift()
    

    x, y = win.winfo_pointerxy()
    a, b = win.winfo_rootx(), win.winfo_rooty()

    hovering = (a <= x <= a + win.winfo_width() and b <= y <= b + win.winfo_height())
    if hasattr(win, "_bar"):
        if hovering:
            win._bar.place(x = 0, y = 0, relwidth = 1, height = 20)
            win._bar.lift()

        else:
            win._bar.place_forget()
    
    win.after(100, lambda: forceTopLayer(win))
def createTitleBar(win): #bad name but not tryna go and rename everywhere
    target = win
    target.bind("<Button-1>", lambda e: setattr(win, "_drag", (e.x_root - win.winfo_x(), e.y_root - win.winfo_y())))
    target.bind("<B1-Motion>", lambda e: win.geometry(f"+{e.x_root - win._drag[0]}+{e.y_root - win._drag[1]}"))

def defaultWindow():
    defaultWindow = tk.Toplevel(window)
    createTitleBar(defaultWindow)
    defaultWindow.attributes("-topmost", True)
    forceTopLayer(defaultWindow)
    defaultWindow.config(bg = "black")
    defaultWindow.overrideredirect(False)
    defaultWindow.overrideredirect(True)
    defaultWindow.geometry("+0+0")
    label = tk.Label(defaultWindow, text = "ZoomIn Running", fg = "white", bg = "black", padx = 10, pady = 10)
    label.pack(pady = 5)
def popup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation", recentWords = []):
    window.after(0, lambda: doPopup(info, summary, definition, synonyms, pronounciation, recentWords))
def doPopup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation", recentWords = []):
    for child in window.winfo_children():
        child.destroy()
    #while (info == "X-Ray Summary Loading" or summary == "Wiki Summary Loading" or definition == "Definition Loading" or synonyms == "Synonyms Loading" or pronounciation == "Pronunciation Loading"):
    #    window.update()
    meaning(info, summary, definition, synonyms, pronounciation, recentWords)
def settings(prevWindow):
    global c1, c2, offon, defLang, online
    for child in window.winfo_children():
        child.destroy()
    settingsWindow = tk.Toplevel(window)
    createTitleBar(settingsWindow)
    settingsWindow.attributes("-topmost", True)
    forceTopLayer(settingsWindow)
    settingsWindow.overrideredirect(False)
    settingsWindow.overrideredirect(True)
    x, y = settingsWindow.winfo_pointerxy()
    if x>= 0 and y >= 0:
        settingsWindow.geometry(f"400x300+{x}+{y}")
    else:
        settingsWindow.geometry("400x300+0+0")
    placeWindow(settingsWindow)
    settingsWindow.configure(bg = "black")
    label = tk.Label(settingsWindow, text = "Settings", fg = "white", bg = "black", padx = 10, pady = 10)
    label.pack(pady = 5)
    underline = tk.Frame(
        settingsWindow, 
        height = 2, 
        width = 300, 
        bg = "white"
    ).pack()
    backToWindow = tk.Button(
        settingsWindow,
        text = "Back",
        command = lambda: switch(settingsWindow, prevWindow, "useless", "useless", "useless", "useless", "useless", ["useless"])
    )
    backToWindow.place(x = 10, y = 6, anchor = "nw")
    def toggleDarkMode():
        if offon.get() == "on":
           c1 = "black"
           c2 = "white"
            
        else:
            c1 = "white"
            c2 = "black"
    darkModeSwitch = tk.Checkbutton(
        settingsWindow,
        text = "Enable Dark Mode",
        variable = offon,
        onvalue = "on",
        offvalue = "off",
        fg = "white",
        bg = "black",
        selectcolor = "black",
        command = toggleDarkMode,
    )
    darkModeSwitch.place(x = 10, y = 50, anchor = "nw")

    print(f"Online dictionary set to: {online.get()}")
    onlineButton = tk.Checkbutton(
        settingsWindow,
        text = "Online Dictionary (default: offline)",
        variable = online,
        onvalue = True,
        offvalue = False,
        fg = "white",
        bg = "black",
        selectcolor = "black",
    )
    
    onlineButton.place(x = 10, y = 70, anchor = "nw")
    second = ttk.Combobox(
        settingsWindow,
        textvariable = tk.StringVar(value = "English"),
        values = ["Spanish", "French", "German", "Italian", "Portuguese", "Korean", "Hindi"],
        state = "readonly",

    )
    second.current(0)
    second.place(x = 10, y = 90, anchor = "nw")
    def updateLang():
        defLang = second.get()
    second.bind("<<ComboboxSelected>>", lambda event: updateLang())
def translation(info, summary, definition, synonyms, pronounciation, recentWords):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    translationWindow = tk.Toplevel(window)
    createTitleBar(translationWindow)
    translationWindow.attributes("-topmost", True)
    forceTopLayer(translationWindow)
    translationWindow.overrideredirect(False)
    translationWindow.overrideredirect(True)
    x, y = translationWindow.winfo_pointerxy()
    if x >= 0 and y >= 0:
        translationWindow.geometry(f"400x300+{x}+{y}")
    else:
        translationWindow.geometry("400x300+0+0")
    placeWindow(translationWindow)
    translationWindow.configure(bg = "black")

    title = tk.Label(translationWindow, text = "Translation", font = ("Lucida Grande", 16), fg = "white", bg = "black")
    title.pack()
    underline = tk.Frame(
        translationWindow, 
        height = 2, 
        width = 300, 
        bg = "white"
    ).pack()
    close = tk.Button(
        translationWindow, 
        text = "Close", 
        command = lambda: switch(translationWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)

    switchToRecents = tk.Button(
        translationWindow, 
        text = "<--", 
        command = lambda: switch(translationWindow, "recents", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "left", anchor = "w", padx = 10)
    lang = tk.StringVar(value = "Spanish")
    options = ["Spanish", "French", "German", "Italian", "Portuguese", "Korean", "Hindi"]
    dropdown = ttk.Combobox(
        translationWindow,
        textvariable = lang,
        values = options,
        state = "readonly"
    )
    dropdown.pack(pady = 10)
    textFrame = tk.Frame(translationWindow, bg = "black")
    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)

   

    

    

    content = tk.Text(
        textFrame, 
        font = ("Lucida Grande", 10), 
        fg = "white", 
        bg = "black", 
        wrap = "word"
    )
    content.pack(fill = "both", expand = True)
    
    
    
    
    def updateTranslation():
            destin = "es" if lang.get() == "Spanish" else "fr" if lang.get() == "French" else "de" if lang.get() == "German" else "it" if lang.get() == "Italian" else "pt" if lang.get() == "Portuguese" else "ko" if lang.get() == "Korean" else "hi" if lang.get() == "Hindi" else "es"
            if not recentWords:
                return
            
            word = recentWords[len(recentWords) - 1]
            if not word or word.strip() == "":
                return

            translator = Translator()
            transalated = translator.translate(word, dest = destin)
            
            content.config(state= "normal")
            content.delete("1.0", "end")
            content.insert("1.0", transalated.text)
            content.config(state= "disabled")
    dropdown.bind("<<ComboboxSelected>>", lambda event: updateTranslation())
    updateTranslation()
    copyButton = tk.Button(
        translationWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, "\n".join(content.get("1.0", "end").splitlines()))
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")
def recents(info, summary, d, synonyms, pronounciation, recentWords):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    recentsWindow = tk.Toplevel(window)
    createTitleBar(recentsWindow)
    recentsWindow.attributes("-topmost", True)
    forceTopLayer(recentsWindow)
    recentsWindow.overrideredirect(False)
    recentsWindow.overrideredirect(True)
    x, y = recentsWindow.winfo_pointerxy()
    if x >= 0 and y >= 0:
        recentsWindow.geometry(f"400x300+{x}+{y}")
    else:
        recentsWindow.geometry("400x300+0+0")
    placeWindow(recentsWindow)
    recentsWindow.configure(bg = "black")

    title = tk.Label(recentsWindow, text = "Recent Words", font = ("Lucida Grande", 16), fg = "white", bg = "black")
    title.pack()
    underline = tk.Frame(
        recentsWindow, 
        height = 2, 
        width = 300, 
        bg = "white"
    ).pack()
    close = tk.Button(
        recentsWindow, 
        text = "Close", 
        command = lambda: switch(recentsWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)
    switchToXRay = tk.Button(
        recentsWindow, 
        text = "<--", 
        command = lambda: switch(recentsWindow, "xRay", info, summary, d, synonyms, pronounciation, recentWords)
    ).pack(side = "left", anchor = "w", padx = 10)
    switchToTranslation = tk.Button(
        recentsWindow, 
        text = "-->", 
        command = lambda: switch(recentsWindow, "translation", info, summary, d, synonyms, pronounciation, recentWords)
    ).pack(side = "right", anchor = "e", padx = 10)
    copyButton = tk.Button(
        recentsWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, "\n".join(recentWords))
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")
    
    
    textFrame = tk.Frame(recentsWindow, bg = "black")

    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)
    content = tk.Text(
        textFrame, 
        font = ("Lucida Grande", 10), 
        fg = "white", 
        bg = "black", 
        wrap = "word"
    )
    content.pack(
        padx = 15, 
        pady = 10, 
        fill = "both", 
        expand = True
    )
    #scrollbar = tk.Scrollbar(textFrame)
    #scrollbar.pack(side = "right", fill = "y")
    
    #scrollbar.config(command = content.yview)

    content.config(state = "normal")
    
    content.delete("1.0", "end")
    content.tag_configure("center", justify = "center")
    for i, word in enumerate(recentWords):
        tag = "word" + str(i)
        content.tag_configure(tag, foreground = "white", font = ("Lucida Grande", 10, "bold"), underline = True)
        content.tag_bind(tag, "<Button-1>", lambda event, w = word: sendToWindow.sendToWindow(w))
        content.tag_bind(tag, "<Enter>", lambda event, t = tag: content.config(cursor = "pointinghand"))
        content.tag_bind(tag, "<Leave>", lambda event: content.config(cursor = ""))





        content.insert("end", word[0].upper() + word[1:], ("center", tag))
        content.insert("end", "\n", "center")
        
    #content.config(yscrollcommand = scrollbar.set)
    content.config(state = "disabled")
    
    
def xRay(info, summary, definition, synonyms, pronounciation, recentWords):
    for child in window.winfo_children():
        child.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    xRayWindow = tk.Toplevel(window)
    createTitleBar(xRayWindow)
    xRayWindow.attributes("-topmost", True)
    forceTopLayer(xRayWindow)
    xRayWindow.overrideredirect(False)
    xRayWindow.overrideredirect(True)
    x, y = xRayWindow.winfo_pointerxy()
    if x >= 0 and y >= 0:
        xRayWindow.geometry(f"400x300+{x}+{y}")
    else:
        xRayWindow.geometry("400x300+0+0")
    placeWindow(xRayWindow)
    xRayWindow.configure(bg="black")



    title = tk.Label(
        xRayWindow, 
        text = "X-Ray", 
        font = ("Lucida Grande", 16), 
        fg = "white", 
        bg = "black"
    )
    title.pack()
    underline = tk.Frame(
        xRayWindow, 
        height = 2, 
        width = 300, 
        bg = "white"
    ).pack()
    #content = tk.Label(xRayWindow, text = "\n" + info, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    close = tk.Button(
        xRayWindow, 
        text = "Close", 
        command = lambda: switch(xRayWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)
    switchToWiki = tk.Button(
        xRayWindow, 
        text = "<--", 
        command = lambda: switch(xRayWindow, "wiki", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "left", anchor = "w", padx = 10)
    switchToRecents = tk.Button(
        xRayWindow,
        text = "-->",
        command = lambda: switch(xRayWindow, "recents", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "right", anchor = "e", padx = 10)
    copyButton = tk.Button(
        xRayWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, content.get("1.0", "end").strip())
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")

    textFrame = tk.Frame(xRayWindow, bg = "black")
    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)
    #scrollbar = tk.Scrollbar(textFrame)
    #scrollbar.pack(side = "right", fill = "y")
    
    content = tk.Text(
        textFrame, 
        font = ("Lucida Grande", 10), 
        fg = "white", 
        bg = "black", 
        wrap = "word"
    )
    content.pack(padx = 15, pady = 10, fill = "both", expand = True)
    #scrollbar.config(command = content.yview)

    content.config(state = "normal")
    content.delete("1.0", "end")
    initialText = info[0] if isinstance(info, list) else info
    content.insert("1.0", initialText)
    content.config(state = "disabled")

    def updateContent():
        if not xRayWindow.winfo_exists():
            return
        text = info[0] if isinstance(info, list) else info
        if text != "X-Ray Summary Loading":
            content.config(state = "normal")
            content.delete("1.0", "end")
            content.insert("1.0", text)
            content.config(state = "disabled")
        else:
            window.after(200, updateContent)
    if initialText == "X-Ray Summary Loading":
        window.after(200, updateContent)
def wiki(info, summary, definition, synonyms, pronounciation, recentWords):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    wikiWindow = tk.Toplevel(window)
    createTitleBar(wikiWindow)
    wikiWindow.attributes("-topmost", True)
    forceTopLayer(wikiWindow)
    wikiWindow.overrideredirect(False)
    wikiWindow.overrideredirect(True)
    x, y = wikiWindow.winfo_pointerxy()
    if x >= 0 and y >= 0:
        wikiWindow.geometry(f"400x300+{x}+{y}")
    else:
        wikiWindow.geometry("400x300+0+0")
    placeWindow(wikiWindow)
    wikiWindow.configure(bg = "black")
    title = tk.Label(
        wikiWindow, 
        text = "Wikipedia", 
        font = ("Lucida Grande", 16), 
        fg = "white", 
        bg = "black"
    ).pack()
    underline = tk.Frame(wikiWindow, height = 2, width = 300, bg = "white").pack()
    close = tk.Button(
        wikiWindow, 
        text = "Close", 
        command = lambda: switch(wikiWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)
    switchToXRay = tk.Button(wikiWindow, 
        text = "-->", 
        command = lambda: switch(wikiWindow, "xRay", info, summary, definition, synonyms, pronounciation, recentWords), 
        bg = "black"
    ).pack(side = "right", anchor = "e", padx = 10)
    
    switchToDefinition = tk.Button(
        wikiWindow, 
        text = "<--", 
        command = lambda: switch(wikiWindow, "meaning", info, summary, definition, synonyms, pronounciation, recentWords), 
        bg = "black"
    ).pack(side = "left", anchor = "w", padx = 10)

    copyButton = tk.Button(
        wikiWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, summary)
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")
    txt = tk.Frame(wikiWindow, bg = "black")
    txt.pack(side = "bottom", fill = "both", pady = 8, padx = 10, expand = True)
    content = tk.Text(txt, fg = "white", bg = "black", wrap = "word", font = ("Lucida Grande", 10))
    #scrollbar = tk.Scrollbar(txt)
    #scrollbar.pack(side = "right", fill = "y")
    content.pack(fill = "both", expand = True)
    #text = "\nWikipedia Summary:" + summary, font = ("Lucida Grande", 10)
    content.insert("1.0", "\nWikipedia Summary:" + summary)
    
    #content.config(yscrollcommand = scrollbar.set)
    
def meaning(info, summary, definition, synonyms, pronounciation, recentWords):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    if isinstance(definition, str):
        definition = [definition]
    ind = [0]
    allDefs = ""
    for i in range(len(definition)):
        allDefs += str(i + 1) + ". " + definition[i]
        if i < len(definition) - 1:
            allDefs += "\n\n"
    fullText = allDefs + "\n\nSynonyms: " + str(synonyms) + "\n\nPronunciation: " + str(pronounciation)
    definitionWindow = tk.Toplevel(window)    
    createTitleBar(definitionWindow)
    definitionWindow.attributes("-topmost", True)
    forceTopLayer(definitionWindow)
    definitionWindow.overrideredirect(False)
    definitionWindow.overrideredirect(True)
    definitionWindow.geometry("400x300+0+0")
    placeWindow(definitionWindow)
    definitionWindow.configure(bg = "black")
    title = tk.Label(definitionWindow, text = "Definition", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(definitionWindow, height = 2, width = 300, bg = "white").pack()
    def showDef():
        i = ind[0]
        header = "Definition " + str(i + 1) + "/" + str(len(definition)) + ": " + definition[i]
        if len(definition) > 1:
            thing = "\n\nPress buttons to switch definitions"
        else:
            thing = ""
        text = header + "\n\nSynonyms: " + str(synonyms) + "\n\nPronounciation: " + str(pronounciation) + thing
        content.config(state = "normal")
        content.delete("1.0", "end")
        content.insert("1.0", text)
        content.config(state = "disabled")
    def verp(event = None): # opposite of prev lol
        nonlocal definition
        if ind[0] < len(definition) - 1:
            ind[0] += 1
            if not definition:
                definition = ["Definition Not Found"]
            showDef()
    def prev(event = None):
        nonlocal definition
        if ind[0] > 0:
            ind[0] -= 1
            if not definition:
                definition = ["Definition Not Found"]
            showDef()
    nav = tk.Frame(definitionWindow, bg = "black")
    nav.pack(side = "bottom", fill = "x", pady = 8, padx = 10)
    prevDef = tk.Button(nav, text= "< Def", command = prev).pack(side = "left", padx = 4)
    verpDef = tk.Button(nav, text= "Def >", command = verp).pack(side = "right", padx = 4)
    switchToWiki = tk.Button(
        definitionWindow, 
        text = "-->", 
        command = lambda: switch(definitionWindow, "wiki", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "right", anchor = "e", padx = 10)
    close = tk.Button(
        nav, 
        text = "Close", 
        command = lambda: switch(definitionWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)

    copyButton = tk.Button(
        definitionWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, content.get("1.0", "end"))
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")

    settingsButton = tk.Button(
        definitionWindow,
        text = "Settings",
        command = lambda: switch(definitionWindow, "settings", "useless", "useless", "useless", "useless", "useless", ["useless"], "meaning")
    )
    
    settingsButton.place(x = 10, y = 6, anchor = "nw")

    textFrame = tk.Frame(definitionWindow, bg = "black")
    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)
    #scrollbar = tk.Scrollbar(textFrame)
    #scrollbar.pack(side = "right", fill = "y")
    
    content = tk.Text(textFrame, font = ("Lucida Grande", 10), fg = "white", bg = "black", wrap = "word")
    content.pack(padx = 15, pady = 10, fill = "both", expand = True)
    #scrollbar.config(command = content.yview)
    if not definition:
        definition = ["Definition Not Found"]
    showDef()
def switch(currentWindow, targetWindow, info, summary, definition, synonyms, pronounciation, recentWords, prevName = None):
    global lastPos
    if targetWindow != "defaultWindow":
        lastPos = currentWindow.winfo_rootx(), currentWindow.winfo_rooty() - 32
    else:
        lastPos = None
    currentWindow.destroy()
    if targetWindow == "xRay":
        xRay(info, summary, definition, synonyms, pronounciation, recentWords)
    elif targetWindow == "wiki":
        wiki(info, summary, definition, synonyms, pronounciation, recentWords)
    elif targetWindow == "meaning":
        meaning(info, summary, definition, synonyms, pronounciation, recentWords)
    elif targetWindow == "defaultWindow":
        defaultWindow()
    elif targetWindow == "recents":
        recents(info, summary, definition, synonyms, pronounciation, recentWords)
    elif targetWindow == "translation":
        translation(info, summary, definition, synonyms, pronounciation, recentWords)
    elif targetWindow == "settings":
        settings(prevName)
def doCopy(button, text):
    pyperclip.copy(text)
    button.config(text = "Copied!")
def placeWindow(window, size = "400x300"):
    global lastPos
    w, h = map(int, size.split("x"))
    if lastPos is not None:
        window.geometry(f"{size}+{lastPos[0]}+{lastPos[1]}")
    else:
        x, y = window.winfo_pointerxy()
        if x >= 0 and y >= 0:
            xPos = max(0, x - w)
            yPos = max(0, y - h)
            lastPos = (xPos, yPos)
            window.geometry(f"{size}+{xPos}+{yPos}")
        else:
            window.geometry(size +"+0+0")