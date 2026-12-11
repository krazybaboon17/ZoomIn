import wikipedia
wikipedia.set_user_agent("ZoomIn")
def getWikipediaSummary(word):
    summary = wikipedia.summary(word, sentences = 2, auto_suggest = False)
    return summary
print(getWikipediaSummary("war"))