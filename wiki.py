import wikipedia
wikipedia.set_user_agent("ZoomIn/1.0 (https://github.com/krazybaboon17/ZoomIn/tree/main)")
def getWikipediaSummary(word):
    try:
        return wikipedia.summary(word, sentences = 2, auto_suggest = False)
    except wikipedia.exceptions.DisambiguationError as exception:
        for option in exception.options:
            try:
                return wikipedia.summary(option, sentences = 2, auto_suggest = False)
            except:
                continue
        return "No Wiki Summary found for this word"
    except wikipedia.exceptions.PageError:
        try:
            return wikipedia.summary(word, sentences = 3, auto_suggest = True)
        except:
            return "No Wiki Summary found for this word"
    except Exception:
        return "No Wiki Summary found for this word"
