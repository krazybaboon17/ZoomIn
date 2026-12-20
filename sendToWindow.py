import wiki
import defi
import window
import xray
import threading
from pathlib import Path
appDir = Path.home() / ".zoomin"
appDir.mkdir(parents=True, exist_ok=True)
recentsPath = appDir / "recents.txt"
global recentWords
if recentsPath.exists():
    with open(recentsPath, "r") as f:
        x = f.read()
else:
    x = ""
recentWords = [w.strip() for w in x.split(",") if w.strip()][-15:]

def sendToWindow(word, online):
    if not recentWords or recentWords[-1] != word:
        recentWords.append(word)
    recentWords[:] = [w for w in recentWords if w][-15:]
    with open(recentsPath, "w") as f:
        f.write(",".join(recentWords))
    """recentWords.append(word)
    if (len(recentWords) > 15):
        recentWords.pop(0)
    f = open("recents.txt", "w")
    for i in range(len(recentWords)):
        if recentWords[i] == "":
            recentWords.pop(i)
            break
    for w in recentWords:
        f.write(w + ",")
    f.close()
    """
    print(recentWords)
    source = xray.getPdfOrUrl()
    summary = wiki.getWikipediaSummary(word)
    otherStuff = defi.formatParams(word, online)
    otherStuff.append(summary)
    xrayInfo = ["X-Ray Summary Loading"]
    def fetch():
        try:
            xrayInfo[0] = xray.getXraySummary(word, xray.getRelevantPages(word, source))
        except Exception as e:
            print(f"Error fetching X-Ray summary: {e}")
            xrayInfo[0] = "Error fetching X-Ray summary"
    threading.Thread(target = fetch, daemon = True).start()
    #info = xray.getXraySummary(word, xray.getRelevantPages(word, xray.getPdfOrUrl()))
    if len(word) > 120:
        xrayInfo[0] = "<Content too long to display>"
        summary = "<Content too long to display>"
    window.popup(xrayInfo, "\n\n" + summary, otherStuff[0], otherStuff[1], otherStuff[2], recentWords)

