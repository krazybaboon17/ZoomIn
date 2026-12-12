import wikipedia
wikipedia.set_user_agent("ZoomIn/1.0 (https://github.com/krazybaboon17/ZoomIn/tree/main)")
def getWikipediaSummary(word):
    try:
        summary = wikipedia.summary(word, sentences = 2, auto_suggest = False)
    except wikipedia.exceptions.DisambiguationError as exception:
        options = [opt for opt in exception.options]
        summary = wikipedia.summary(options[0], sentences = 2, auto_suggest = False)
    except wikipedia.exceptions.PageError:
        try:
            summary = wikipedia.sumary(word, sentences = 3, auto_suggest = True)
        except:
            summary = "No Wiki Summary found for this word"
    except Exception as exception:
        summary = "Could not get Wiki Summary"
    return summary
print(getWikipediaSummary("war"))