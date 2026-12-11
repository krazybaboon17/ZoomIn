import tkinter as tk
window = None
xRayWindow = None
wikiWindow = None

window = tk.Tk()
window.withdraw()
def defaultWindow():
    
    window = tk.Tk()
    window.geometry("+0+0")
    label = tk.Label(window, text = "ZoomIn Running", fg = "white", bg = "black", padx = 10, pady = 10)
    label.pack()
    window.mainloop()
def popup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation"):
    window.after(0, lambda: doPopup(info, summary, definition, synonyms, pronounciation))
def doPopup(info = "info", summary = "summary", definition = "definition", synonyms = "synonyms", pronounciation = "pronounciation"):
    for child in window.winfo_children():
        child.destroy()
    meaning(info, summary, definition, synonyms, pronounciation)
def xRay(info, summary, definition, synonyms, pronounciation):
    for child in window.winfo_children():
        child.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    xRayWindow = tk.Toplevel(window)
    xRayWindow.geometry("400x300+0+0")
    xRayWindow.configure(bg="black")
    title = tk.Label(xRayWindow, text = "X-Ray", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(xRayWindow, height = 2, width = 300, bg = "white").pack()
    content = tk.Label(xRayWindow, text = "\n" + info, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    close = tk.Button(xRayWindow, text = "Close", command = lambda: switch(xRayWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless")).pack(side = "bottom", pady = 10)
    switchToWiki = tk.Button(xRayWindow, text = "<--", command = lambda: switch(xRayWindow, "wiki", info, summary, definition, synonyms, pronounciation)).pack(side = "left", anchor = "w", padx = 10)
    
    xRayWindow.mainloop()
def wiki(info, summary, definition, synonyms, pronounciation):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    wikiWindow = tk.Toplevel(window)
    wikiWindow.geometry("400x300+0+0")
    wikiWindow.configure(bg = "black")
    title = tk.Label(wikiWindow, text = "Wikipedia", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(wikiWindow, height = 2, width = 300, bg = "white").pack()
    content = tk.Label(wikiWindow, text = "\nWikipedia Summary:" + summary, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    close = tk.Button(xRayWindow, text = "Close", command = lambda: switch(wikiWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless")).pack(side = "bottom", pady = 10)
    switchToXRay = tk.Button(wikiWindow, text = "-->", command = lambda: switch(wikiWindow, "xRay", info, summary, definition, synonyms, pronounciation), bg = "black").pack(side = "right", anchor = "e", padx = 10)
    
    switchToDefinition = tk.Button(wikiWindow, text = "<--", command = lambda: switch(wikiWindow, "meaning", info, summary, definition, synonyms, pronounciation), bg = "black").pack(side = "left", anchor = "w", padx = 10)
    
    wikiWindow.mainloop()
def meaning(info, summary, definition, synonyms, pronounciation):
    for child in window.winfo_children():
        child.destroy()
    if xRayWindow != None:
        xRayWindow.destroy()
    if wikiWindow != None:
        wikiWindow.destroy()
    definitionWindow = tk.Toplevel(window)     
    definitionWindow.geometry("400x300+0+0")
    definitionWindow.configure(bg = "black")
    title = tk.Label(definitionWindow, text = "Definition", font = ("Lucida Grande", 16), fg = "white", bg = "black").pack()
    underline = tk.Frame(definitionWindow, height = 2, width = 300, bg = "white").pack()
    content = tk.Label(definitionWindow, text = "\nDefinition: " + definition + "\n\nSynonyms: " + synonyms + "\n\nPronounciation: " + pronounciation, font = ("Lucida Grande", 10), fg = "white", bg = "black", wraplength = 350).pack()
    close = tk.Button(xRayWindow, text = "Close", command = lambda: switch(definitionWindow, "defaultWindow", "useless", "useless", "useless", "useless", "useless")).pack(side = "bottom", pady = 10)
    switchToWiki = tk.Button(definitionWindow, text = "-->", command = lambda: switch(definitionWindow, "wiki", info, summary, definition, synonyms, pronounciation)).pack(side = "right", anchor = "e", padx = 10)
    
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
