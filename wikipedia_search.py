import wikipedia

def search_wikipedia(query: str) -> str:
    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except:
        return "I couldn't find anything relevant on Wikipedia."
