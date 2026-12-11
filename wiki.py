import wikipedia
def getWikipediaSummary(word):
    summary = wikipedia.summary(word, sentences = 2)
    return summary
print(getWikipediaSummary("war"))