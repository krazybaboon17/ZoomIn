import wiki
import defi
import window
import xray
import threading
global recentWords
f = open("recents.txt", "r")  
x = f.readline()  
f.close()
f = open("recents.txt", "w")
if len(x) < 1:
    recentWords = []
else:
    for i in range(len(x) - 1):
        if not (x[i + 1] == "," and x[i] == ","):
            f.write(x[i])
    
    recentWords = x.strip().split(",")
    for i in range(len(recentWords)):
        if recentWords[i] == "":
            recentWords.pop(i)
            break
f.close()

def sendToWindow(word, online):
    recentWords.append(word)
    f = open("recents.txt", "w")
    for i in range(len(recentWords)):
        if recentWords[i] == "":
            recentWords.pop(i)
            break
    for word in recentWords:
        f.write(word + ",")
    f.close()
    if (len(recentWords) > 15):
        recentWords.pop(0)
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
        info = "<Content too long to display>"
        summary = "<Content too long to display>"
    window.popup(xrayInfo, "\n\n" + summary, otherStuff[0], otherStuff[2], otherStuff[1], recentWords)

