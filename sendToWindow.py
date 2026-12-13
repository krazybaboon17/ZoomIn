import wiki
import defi
import window
import xray
def sendToWindow(word):
    summary = wiki.getWikipediaSummary(word)
    otherStuff = defi.formatParams(word)
    otherStuff.append(summary)
    info = xray.getXraySummary(word, xray.getRelevantPages(word, xray.getPdfOrUrl()))
    if len(word) > 120:
        info = "<Content too long to display>"
        summary = "<Content too long to display>"
    window.popup(info, "\n\n" + summary, otherStuff[0], otherStuff[2], otherStuff[1])

