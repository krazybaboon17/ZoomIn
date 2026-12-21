import tkinter as tk
#im a code hoarder i dont delete nun i js comment it
from tkinter import ttk
import customtkinter as ctk
from pathlib import Path
window = None
xRayWindow = None
wikiWindow = None
titleFont = ("Charter", 14, "bold")
bodyFont = ("Charter", 12)
uiFont = ("Helvetica Neue", 10)
monoFont = ("Menlo", 10)
import sendToWindow
import pyperclip
from googletrans import Translator
window = tk.Tk()
window.overrideredirect(False)
window.overrideredirect(True)
window.withdraw()
window.attributes("-topmost", True)
lastPos = None
c1 = "#1C1C1E"
c2 = "#F5F5F7"
c3 = "#3A3A3C"
offon = tk.StringVar(value="on")


online = tk.BooleanVar(value = False)
defLang = "Spanish"
appDir = Path.home() / ".zoomin"
appDir.mkdir(parents=True, exist_ok=True)
setPath = appDir / "settings.txt"
if setPath.exists():
    with open(setPath, "r") as f:
        lines = f.readlines()
        if len(lines) >= 5:
            c1 = lines[0].strip()
            c2 = lines[1].strip()
            offon.set(lines[2].strip())
            online.set(lines[3].strip() == "True")
            defLang = lines[4].strip()
c3 = "#1F1F1F" if offon.get() == "on" else "#E5E5E5"

thing = [c1, c2, offon.get(), online.get(), defLang]

def addTabs(win, active, info, summary, definition, synonyms, pronounciation, recentWords):
    tabs = tk.Frame(win, bg=c1)
    tabs.pack(fill="x", padx = 8, pady = (4, 6))

    items = [("Def", "meaning"), ("Wiki", "wiki"), ("X-Ray", "xRay"), ("Recents", "recents"), ("Translate", "translation")]
    for i, (label, target) in enumerate(items):
        tabs.columnconfigure(i, weight=1, uniform = "tab")
        btn = betterButton(tabs, label, command=lambda t=target: switch(win, t, info, summary, definition, synonyms, pronounciation, recentWords), active = (active == target))
        btn.grid(row=0, column=i, sticky="ew", padx = 1)
    tk.Frame(win, height=2, bg=c2).pack(fill="x", padx=8)
def forceTopLayer(win):
    global c1, c2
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
    global c1, c2
    target = win
    def onPress(event):
        win._drag = (event.x_root - win.winfo_x(), event.y_root - win.winfo_y())
    def onDrag(event):
        x = event.x_root - win._drag[0]
        y = event.y_root - win._drag[1]
        maxX = win.winfo_screenwidth() - win.winfo_width()
        maxY = win.winfo_screenheight() - win.winfo_height()
        x = max(0, min(x, maxX))
        y = max(0, min(y, maxY))
        win.geometry(f"+{x}+{y}")
    
    target.bind("<Button-1>", onPress)
    target.bind("<B1-Motion>", onDrag)
def defaultWindow():
    global c1, c2
    defaultWindow = tk.Toplevel(window)
    createTitleBar(defaultWindow)
    defaultWindow.attributes("-topmost", True)
    forceTopLayer(defaultWindow)
    defaultWindow.config(bg = c1)
    defaultWindow.overrideredirect(False)
    defaultWindow.overrideredirect(True)
    defaultWindow.update_idletasks()
    w = defaultWindow.winfo_reqwidth()
    x = defaultWindow.winfo_screenwidth() - w
    defaultWindow.geometry(f"+{x}+0")
    label = tk.Label(defaultWindow, font = bodyFont,text = "ZoomIn Running", fg = c2, bg = c1, padx = 10, pady = 10)
    label.pack(pady = 5)
    hover = [None]
    def openLastWord(event = None):
        if sendToWindow.recentWords:
            lastWord = sendToWindow.recentWords[-1]
            if defaultWindow.winfo_exists():
                defaultWindow.destroy()
            sendToWindow.sendToWindow(lastWord, online.get())
    def onEnter(event = None):
        if hover[0] is None:
            hover[0] =defaultWindow.after(300, openLastWord)
    def onLeave(event = None):
        if hover[0] is not None:
            defaultWindow.after_cancel(hover[0])
            hover[0] = None
    defaultWindow.bind("<Enter>", onEnter)
    defaultWindow.bind("<Leave>", onLeave)
    label.bind("<Enter>", onEnter)
    label.bind("<Leave>", onLeave)
    #only works for click ig idk why not tryna figure out. This works fine ig so letting it be.
def popup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation", recentWords = []):
    global c1, c2
    window.after(0, lambda: doPopup(info, summary, definition, synonyms, pronounciation, recentWords))
def doPopup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation", recentWords = []):
    global c1, c2
    for child in window.winfo_children():
        child.destroy()
    #while (info == "X-Ray Summary Loading" or summary == "Wiki Summary Loading" or definition == "Definition Loading" or synonyms == "Synonyms Loading" or pronounciation == "Pronunciation Loading"):
    #    window.update()
    meaning(info, summary, definition, synonyms, pronounciation, recentWords)
def settings(prevWindow = None, info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation", recentWords = []):
    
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
    settingsWindow.configure(bg = c1)
    label = tk.Label(settingsWindow, font = titleFont, text = "Settings", fg = c2, bg = c1, padx = 10, pady = 10)
    label.pack(pady = 5)
    underline = tk.Frame(
        settingsWindow, 
        height = 2, 
        width = 300, 
        bg = c2
    ).pack()
    backToWindow = betterButton(
        settingsWindow,
        text = "Back",
        command = lambda: switch(settingsWindow, prevWindow, info, summary, definition, synonyms, pronounciation, recentWords)
    )
    backToWindow.place(x = 10, y = 6, anchor = "nw")
    def toggleDarkMode():
        
        global c1, c2, c3
        global thing
        if offon.get() == "on":
           c1 = "#1C1C1E"
           c2 = "#F5F5F7"
           c3 = "#1F1F1F"
           thing[0] = c1
           thing[1] = c2
        else:
            c1 = "#F5F5F7"
            c2 = "#1C1C1E"
            c3 = "#E5E5E5"
            thing[0] = c1
            thing[1] = c2
        thing[2] = offon.get()
        thing[3] = online.get()
        thing[4] = defLang
        saveSettings()
            
    ctk.CTkSwitch(
        settingsWindow,
        text = "Enable Dark Mode",
        variable = offon,
        font = bodyFont,
        onvalue = "on",
        offvalue = "off",
        fg_color = c3,
        bg_color = c1,
        progress_color = c2,
        text_color = c2,
        command = toggleDarkMode,
    ).pack(anchor = "w", padx = 16, pady = (16, 8))


    def toggleOnline():
        thing[3] = online.get()
        saveSettings()
    ctk.CTkSwitch(
        settingsWindow,
        text = "Online Dictionary + Thesaurus",
        font = bodyFont,
        variable = online,
        onvalue = True,
        offvalue = False,
        fg_color = c3,
        bg_color = c1,
        progress_color = c2,
        text_color = c2,
        command = toggleOnline,
    ).pack(anchor = "w", padx = 16, pady = (0, 12))


    langRow = tk.Frame(settingsWindow, bg = c1)
    langRow.pack(anchor = "w", padx = 16, pady = (0, 8))

    tk.Label(langRow, text = "Default Language:", font = bodyFont, fg = c2, bg = c1).pack(side = "left", padx = (0, 8))
    options = ["Spanish", "French", "German", "Italian", "Portuguese", "Korean", "Hindi"]
    langVar = tk.StringVar(value = defLang)

    def updateLang():
        global defLang
        defLang = langVar.get()
        thing[4] = defLang
        saveSettings()

    ctk.CTkOptionMenu(
        langRow,
        variable = langVar,
        values = options,
        command = lambda _: updateLang(),
        fg_color = c3,
        button_color = c3,  
        button_hover_color = c2,
        text_color = c2,
        dropdown_fg_color = c1,
        dropdown_text_color = c2,
    ).pack(side = "left")
def translation(info, summary, definition, synonyms, pronounciation, recentWords):
    global c1, c2
    global defLang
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
    translationWindow.configure(bg = c1)

    title = tk.Label(translationWindow, font= titleFont, text = "Translation", fg = c2, bg = c1)
    title.pack()
    """underline = tk.Frame(
        translationWindow, 
        height = 2, 
        width = 300, 
        bg = c2
    ).pack()"""
    close = betterButton(
        translationWindow, 
        text = "Close", 
        command = lambda: switch(translationWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)

    """switchToRecents = betterButton(
        translationWindow, 
        text = "<--", 
        command = lambda: switch(translationWindow, "recents", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "left", anchor = "w", padx = 10)"""
    addTabs(translationWindow, "translation", info, summary, definition, synonyms, pronounciation, recentWords)
    lang = tk.StringVar(value = defLang)
    langRow = tk.Frame(translationWindow, bg = c1)
    langRow.pack(pady = (10,4))
    tk.Label(
        langRow,
        text = "Target Language: ",
        font = uiFont,
        fg = "#A3A3A3" if offon.get() == "on" else "#525252",
        bg = c1
    ).pack(side = "left", padx = (0,0))
    options = ["Spanish", "French", "German", "Italian", "Portuguese", "Korean", "Hindi"]
    dropdown = ctk.CTkOptionMenu(
        langRow,
        variable = lang,
        values = options,
        fg_color = c3,
        button_color = c3,
        button_hover_color = c2,
        text_color = c2,
        dropdown_fg_color = c1,
        command = lambda _: updateTranslation()
    )
    dropdown.pack(pady = 10)
    textFrame = tk.Frame(translationWindow, bg = c1)
    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)

   

    

    

    content = tk.Text(
        textFrame,
        font=bodyFont,
        fg=c2,
        bg=c1,
        wrap="word",
        bd=0,
        highlightthickness=0,
        relief="flat",
        padx=6,
        pady=4,
        insertbackground=c2
    )
    content.pack(fill = "both", expand = True)
    
    
    
    
    def updateTranslation():
        global c1, c2
        destin = "es" if lang.get() == "Spanish" else "fr" if lang.get() == "French" else "de" if lang.get() == "German" else "it" if lang.get() == "Italian" else "pt" if lang.get() == "Portuguese" else "ko" if lang.get() == "Korean" else "hi" if lang.get() == "Hindi" else "es"
        if not recentWords:
            return
        
        word = recentWords[len(recentWords) - 1]
        if not word or word.strip() == "":
            return

        try:
            translator = Translator()
            translated = translator.translate(word, dest=destin).text
        except Exception as e:
            translated = f"Translation failed: {e}"
        print(translated)
        content.config(state= "normal")
        content.delete("1.0", "end")
        content.insert("1.0", translated)
        content.config(state= "disabled")
    #dropdown.bind("<<ComboboxSelected>>", lambda event: updateTranslation())
    updateTranslation()
    copyButton = betterButton(
        translationWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, "\n".join(content.get("1.0", "end").splitlines()))
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")
def recents(info, summary, d, synonyms, pronounciation, recentWords):
    global c1, c2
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
    recentsWindow.configure(bg = c1)

    title = tk.Label(recentsWindow, font = titleFont, text = "Recent Words", fg = c2, bg = c1)
    title.pack()
    """underline = tk.Frame(
        recentsWindow, 
        height = 2, 
        width = 300, 
        bg = c2
    ).pack()"""
    close = betterButton(
        recentsWindow, 
        text = "Close", 
        command = lambda: switch(recentsWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)
    """switchToXRay = betterButton(
        recentsWindow, 
        text = "<--", 
        command = lambda: switch(recentsWindow, "xRay", info, summary, d, synonyms, pronounciation, recentWords)
    ).pack(side = "left", anchor = "w", padx = 10)
    switchToTranslation = betterButton(
        recentsWindow, 
        text = "-->", 
        command = lambda: switch(recentsWindow, "translation", info, summary, d, synonyms, pronounciation, recentWords)
    ).pack(side = "right", anchor = "e", padx = 10)"""
    addTabs(recentsWindow, "recents", info, summary, d, synonyms, pronounciation, recentWords)
    copyButton = betterButton(
        recentsWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, "\n".join(recentWords))
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")
    
    
    textFrame = tk.Frame(recentsWindow, bg = c1)

    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)
    content = tk.Text(
        textFrame,
        font=bodyFont,
        fg=c2,
        bg=c1,
        wrap="word",
        bd=0,
        highlightthickness=0,
        relief="flat",
        padx=6,
        pady=4,
        insertbackground=c2,
        spacing1 = 3,
        spacing3 = 4,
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
    content.tag_configure("center", justify = "left")
    for i, word in enumerate(recentWords):
        tag = "word" + str(i)
        content.tag_configure(tag, foreground = c2, font = bodyFont, underline = True)
        content.tag_bind(tag, "<Button-1>", lambda event, w = word: sendToWindow.sendToWindow(w, online.get()))
        content.tag_bind(tag, "<Enter>", lambda event, t = tag: content.config(cursor = "pointinghand"))
        content.tag_bind(tag, "<Leave>", lambda event: content.config(cursor = ""))





        content.insert("end", "- " + word[0].upper() + word[1:], ("center", tag))
        content.insert("end", "\n", "center")
        
    #content.config(yscrollcommand = scrollbar.set)
    content.config(state = "disabled")
    
    
def xRay(info, summary, definition, synonyms, pronounciation, recentWords):
    def insertFormatted(text):
        content.config(state = "normal")
        content.delete("1.0", "end")
        text = text.replace("**", "*")
        i = 0
        while i < len(text):
            start = text.find("*", i)
            if start == -1:
                content.insert("end", text[i:])
                break
            if start + 1 < len(text) and text[start + 1] == " ":
                content.insert("end", text[i:start])
                i = start + 1
                continue
            end = text.find("*", start + 1)
            if end == -1:
                content.insert("end", text[i:])
                break
            content.insert("end", text[i:start])
            content.insert("end", text[start + 1:end], "bold")
            i = end + 1
    global c1, c2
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
    xRayWindow.configure(bg=c1)



    title = tk.Label(
        xRayWindow, 
        text = "X-Ray", 
        font = titleFont, 
        fg = c2, 
        bg = c1
    )
    title.pack()
    """underline = tk.Frame(
        xRayWindow, 
        height = 2, 
        width = 300, 
        bg = c2
    ).pack()"""
    #content = tk.Label(xRayWindow, text = "\n" + info, font = ("Lucida Grande", 10), fg = c2, bg = c1, wraplength = 350).pack()
    close = betterButton(
        xRayWindow, 
        text = "Close", 
        command = lambda: switch(xRayWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)
    """
    switchToWiki = betterButton(
        xRayWindow, 
        text = "<--", 
        command = lambda: switch(xRayWindow, "wiki", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "left", anchor = "w", padx = 10)
    switchToRecents = betterButton(
        xRayWindow,
        text = "-->",
        command = lambda: switch(xRayWindow, "recents", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "right", anchor = "e", padx = 10)
    """
    addTabs(xRayWindow, "xRay", info, summary, definition, synonyms, pronounciation, recentWords)
    copyButton = betterButton(
        xRayWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, content.get("1.0", "end").strip())
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")

    textFrame = tk.Frame(xRayWindow, bg = c1)
    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)
    #scrollbar = tk.Scrollbar(textFrame)
    #scrollbar.pack(side = "right", fill = "y")
    
    content = tk.Text(
        textFrame,
        font=bodyFont,
        fg=c2,
        bg=c1,
        wrap="word",
        bd=0,
        highlightthickness=0,
        relief="flat",
        padx=6,
        pady=4,
        insertbackground=c2
    )
    content.tag_configure("bold",font = ("Charter", 12, "bold"))
    content.pack(padx = 15, pady = 10, fill = "both", expand = True)
    #scrollbar.config(command = content.yview)

    content.config(state = "normal")
    content.delete("1.0", "end")
    initialText = info[0] if isinstance(info, list) else info
    insertFormatted(initialText)
    content.config(state = "disabled")

    def updateContent():
        if not xRayWindow.winfo_exists():
            return
        text = info[0] if isinstance(info, list) else info
        if text != "X-Ray Summary Loading":
            content.config(state = "normal")
            content.delete("1.0", "end")
            insertFormatted(text)
            content.config(state = "disabled")
        else:
            window.after(200, updateContent)
    if initialText == "X-Ray Summary Loading":
        window.after(200, updateContent)
    
def wiki(info, summary, definition, synonyms, pronounciation, recentWords):
    global c1, c2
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
    wikiWindow.configure(bg = c1)
    title = tk.Label(
        wikiWindow, 
        text = "Wikipedia", 
        font = titleFont, 
        fg = c2, 
        bg = c1
    ).pack()
    #underline = tk.Frame(wikiWindow, height = 2, width = 300, bg = c2).pack()
    close = betterButton(
        wikiWindow, 
        text = "Close", 
        command = lambda: switch(wikiWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)
    """switchToXRay = betterButton(wikiWindow, 
        text = "-->", 
        command = lambda: switch(wikiWindow, "xRay", info, summary, definition, synonyms, pronounciation, recentWords), 
    ).pack(side = "right", anchor = "e", padx = 10)
    
    switchToDefinition = betterButton(
        wikiWindow, 
        text = "<--", 
        command = lambda: switch(wikiWindow, "meaning", info, summary, definition, synonyms, pronounciation, recentWords), 
    ).pack(side = "left", anchor = "w", padx = 10)
    """
    addTabs(wikiWindow, "wiki", info, summary, definition, synonyms, pronounciation, recentWords)
    copyButton = betterButton(
        wikiWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, summary)
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")
    txt = tk.Frame(wikiWindow, bg = c1)
    txt.pack(fill = "both", pady = 12, padx = 8, expand = True)
    content = tk.Text(
        txt,
        font=bodyFont,
        fg=c2,
        bg=c1,
        wrap="word",
        bd=0,
        highlightthickness=0,
        relief="flat",
        padx=6,
        pady=4,
        insertbackground=c2
    )
    #scrollbar = tk.Scrollbar(txt)
    #scrollbar.pack(side = "right", fill = "y")
    content.pack(fill = "both", expand = True)
    #text = "\nWikipedia Summary:" + summary, font = ("Lucida Grande", 10)
    content.insert("1.0",summary.strip())
    
    #content.config(yscrollcommand = scrollbar.set)

def meaning(info, summary, definition, synonyms, pronounciation, recentWords):
    global c1, c2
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
    definitionWindow.configure(bg = c1)
    title = tk.Label(definitionWindow, text = "Definition", font = titleFont, fg = c2, bg = c1).pack()
    #underline = tk.Frame(definitionWindow, height = 2, width = 300, bg = c2).pack()
    def showDef():
        i = ind[0]
        if recentWords:
            word = recentWords[-1].upper()
        else:
            word = ""
        if offon.get() == "on":
            mutedColor = "#A3A3A3"
        else:
            mutedColor = "#525252"
        content.tag_configure("word", font = ("Charter", 12, "bold"), foreground = c2)
        content.tag_configure("pron", font = monoFont, foreground = mutedColor)
        content.tag_configure("label", font = ("Charter", 10, "bold"), foreground = mutedColor)

        content.config(state = "normal")
        content.delete("1.0", "end")
        content.insert("end", word + "\n", "word")
        content.insert("end", pronounciation + "\n\n", "pron")
        content.insert("end", "DEFINITION:\n" + definition[ind[0]] + "\n\n")
        content.insert("end", "SYNONYMS: \n" + str(synonyms) + "\n\n", "label")

        content.config(state = "disabled")
        """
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
        """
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
    nav = tk.Frame(definitionWindow, bg = c1)
    nav.pack(side = "bottom", fill = "x", pady = 8, padx = 10)
    prevDef = betterButton(nav, text= "< Def", command = prev).pack(side = "left", padx = 4)
    verpDef = betterButton(nav, text= "Def >", command = verp).pack(side = "right", padx = 4)
    """
    switchToWiki = betterButton(
        definitionWindow, 
        text = "-->", 
        command = lambda: switch(definitionWindow, "wiki", info, summary, definition, synonyms, pronounciation, recentWords)
    ).pack(side = "right", anchor = "e", padx = 10)
    """
    addTabs(definitionWindow, "meaning", info, summary, definition, synonyms, pronounciation, recentWords)
    close = betterButton(
        nav, 
        text = "Close", 
        command = lambda: switch(definitionWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless", ["useless"])
    ).pack(side = "bottom", pady = 10)

    copyButton = betterButton(
        definitionWindow,
        text = "Copy",
        command = lambda: doCopy(copyButton, content.get("1.0", "end"))
    )
    copyButton.place(relx=1.0, x = -10, y = 6, anchor = "ne")

    settingsButton = betterButton(
        definitionWindow,
        text = "Settings",
        command = lambda: switch(definitionWindow, "settings", info, summary, definition, synonyms, pronounciation, recentWords, "meaning")
    )
    
    settingsButton.place(x = 10, y = 6, anchor = "nw")

    textFrame = tk.Frame(definitionWindow, bg = c1)
    textFrame.pack(padx = 12, pady = 8, fill = "both", expand = True)
    #scrollbar = tk.Scrollbar(textFrame)
    #scrollbar.pack(side = "right", fill = "y")
    
    content = tk.Text(
        textFrame,
        font=bodyFont,
        fg=c2,
        bg=c1,
        wrap="word",
        bd=0,
        highlightthickness=0,
        relief="flat",
        padx=6,
        pady=4,
        insertbackground=c2
    )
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
        settings(prevName, info, summary, definition, synonyms, pronounciation, recentWords)
def doCopy(button, text):
    global c1, c2
    pyperclip.copy(text)
    button.configure(text = "Copied!")
def placeWindow(window, size = "400x300"):
    global c1, c2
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
def betterButton(parent, text, command, active = False):
    isDark = offon.get() == "on"
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        corner_radius=5,
        height = 22,
        width=max(44, len(text) * 7 + 14),
        fg_color= c2 if active else c3,
        hover_color=c2 if active else ("#2D2D2D" if offon.get() == "on" else "#D4D4D4"),
        text_color=c1 if active else c2,
        font=("Helvetica Neue", 10, "bold" if active else "normal"),
    )
def saveSettings():
    appDir.mkdir(parents=True, exist_ok=True)
    with open(setPath, "w") as f:
        for item in thing:
            f.write(str(item) + "\n")