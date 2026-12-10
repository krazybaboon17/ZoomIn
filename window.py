import tkinter as tk
window = None
xRayWindow = None
wikiWindow = None
def defaultWindow():
    window = tk.Tk()
    window.geometry("+0+0")
    label = tk.Label(window, text = "ZoomIn Running", fg = "white", bg = "black", padx = 10, pady = 10)
    label.pack()
    defaultWindow.mainloop()
def popup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation"):
    
    if window != None:
        window.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    meaning(info, summary, definition, synonyms, pronounciation)
def xRay(info, summary, definition, synonyms, pronounciation):
    if window != None:
        window.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    xRayWindow = tk.Tk()
    xRayWindow.geometry("400x300+0+0")
    xRayWindow.configure(bg="black")
    title = tk.Label(xRayWindow, text = "X-Ray", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(xRayWindow, height = 2, width = 300, bg = "white").pack()
    content = tk.Label(xRayWindow, text = "\n" + info, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    switchToWiki = tk.Button(xRayWindow, text = "Wikipedia", command = lambda: switch(xRayWindow, "wiki", info, summary, definition, synonyms, pronounciation)).pack()
    switchToDefinition = tk.Button(xRayWindow, text = "Definition", command = lambda: switch(xRayWindow, "meaning", info, summary, definition, synonyms, pronounciation)).pack()
    close = tk.Button(xRayWindow, text = "Close", command = lambda: switch(xRayWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless")).pack()
    xRayWindow.mainloop()
def wiki(info, summary, definition, synonyms, pronounciation):
    if window != None:
        window.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    wikiWindow = tk.Tk()
    wikiWindow.geometry("400x300+0+0")
    wikiWindow.configure(bg = "black")
    title = tk.Label(wikiWindow, text = "Wikipedia", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(wikiWindow, height = 2, width = 300, bg = "white").pack()
    content = tk.Label(wikiWindow, text = "\nWikipedia Summary:" + summary, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    switchToXRay = tk.Button(wikiWindow, text = "X-Ray", command = lambda: switch(wikiWindow, "xRay", info, summary, definition, synonyms, pronounciation)).pack()
    switchToDefinition = tk.Button(wikiWindow, text = "Definition", command = lambda: switch(wikiWindow, "meaning", info, summary, definition, synonyms, pronounciation)).pack()
    close = tk.Button(xRayWindow, text = "Close", command = lambda: switch(wikiWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless")).pack()
    wikiWindow.mainloop()
def meaning(info, summary, definition, synonyms, pronounciation):
    if window != None:
        window.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    definitionWindow = tk.Tk()
    definitionWindow.geometry("400x300+0+0")
    definitionWindow.configure(bg = "black")
    title = tk.Label(definitionWindow, text = "Definition", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(definitionWindow, height = 2, width = 300, bg = "white").pack()
    content = tk.Label(definitionWindow, text = "\nDefinition: " + definition + "\nSynonyms: " + synonyms + "\nPronounciation: " + pronounciation, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    switchToXRay = tk.Button(definitionWindow, text = "X-Ray", command = lambda: switch(definitionWindow, "xRay", info, summary, definition, synonyms, pronounciation)).pack()
    switchToWiki = tk.Button(definitionWindow, text = "Wikipedia", command = lambda: switch(definitionWindow, "wiki", info, summary, definition, synonyms, pronounciation)).pack()
    close = tk.Button(xRayWindow, text = "Close", command = lambda: switch(definitionWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless")).pack()
    definitionWindow.mainloop()
def switch(currentWindow, targetWindow, info, summary, definition, synonyms, pronounciation):
    currentWindow.destroy()
    if targetWindow == "xRay":
        xRay(info, summary, definition, synonyms, pronounciation)
    elif targetWindow == "wiki":
        wiki(info, summary, definition, synonyms, pronounciation)
    elif targetWindow == "meaning":
        meaning(info, summary, definition, synonyms, pronounciation)
    elif targetWindow == "defaultWindow":
        defaultWindow()
popup()