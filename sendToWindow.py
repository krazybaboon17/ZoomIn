import wiki
import defi
import window
def sendToWindow(word):
    summary = wiki.getWikipediaSummary(word)
    otherStuff = defi.formatParams(word)
    otherStuff.append(summary)
    window.popup("info", summary, otherStuff[0], otherStuff[2], otherStuff[1])
sendToWindow("beaver")
