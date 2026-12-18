import tkinter as tk
window = None
xRayWindow = None
wikiWindow = None
import sendToWindow
window = tk.Tk()
window.overrideredirect(False)
window.overrideredirect(True)
window.withdraw()
window.attributes("-topmost", True)
def forceTopLayer(win):
    win.attributes("-topmost", True)
    win.lift()
    win.after(100, lambda: forceTopLayer(win))
def defaultWindow():
    defaultWindow = tk.Toplevel(window)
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
def recents(info, summary, d, synonyms, pronounciation, recentWords):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    recentsWindow = tk.Toplevel(window)
    recentsWindow.attributes("-topmost", True)
    forceTopLayer(recentsWindow)
    recentsWindow.overrideredirect(False)
    recentsWindow.overrideredirect(True)
    recentsWindow.geometry("400x300+0+0")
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
    xRayWindow.attributes("-topmost", True)
    forceTopLayer(xRayWindow)
    xRayWindow.overrideredirect(False)
    xRayWindow.overrideredirect(True)
    xRayWindow.geometry("400x300+0+0")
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
    wikiWindow.attributes("-topmost", True)
    forceTopLayer(wikiWindow)
    wikiWindow.overrideredirect(False)
    wikiWindow.overrideredirect(True)
    wikiWindow.geometry("400x300+0+0")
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
    definitionWindow.attributes("-topmost", True)
    forceTopLayer(definitionWindow)
    definitionWindow.overrideredirect(False)
    definitionWindow.overrideredirect(True)
    definitionWindow.geometry("400x300+0+0")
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
def switch(currentWindow, targetWindow, info, summary, definition, synonyms, pronounciation, recentWords):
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
