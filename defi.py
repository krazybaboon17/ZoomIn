import gzip
import random
from pathlib import Path
import subprocess
import requests
from datamuse import Datamuse
import eng_to_ipa as ipa
import sys
api = Datamuse()

wifi = "Active : TRUE" in subprocess.getoutput("ipconfig getsummary en0")

baseD = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
dictionaryPath = baseD / "dictionary.txt.gz"
thesaurusPath = baseD / "thesaurus.txt.gz"
def isNumberedDef(str):
    if ". " not in str:
        return False
    start, rest = str.split(". ", 1)
    return start.isdigit() and (not rest or rest[0] != "(")
def getDef(word):
    print("using fallback option yessir")
    host = "api.dictionaryapi.dev"
    path = f"/api/v2/entries/en/{word.strip()}"
    url = f"https://{host}{path}"
    response = requests.get(url, timeout = 10)
    if response.status_code != 200:
        return None, None
    data = response.json()
    definitions = []
    for entry in data:
        for meaning in entry.get("meanings", []):
            for definition in meaning.get("definitions", []):
                definitions.append(definition.get("definition"))
    
    return (definitions, None)
def getMeaning(word):
    word = word.strip(".,!?;:\"'()[]“”‘’").upper()
    f = gzip.open(dictionaryPath, "rt")
    anchor = None
    definition = []
    lookForDef = False
    line = f.readline()
    index = 0
    while line != "":
        if line.strip() == word and not lookForDef:
            anchor = index
            
            lookForDef = True
        elif lookForDef:
            if line.strip().isupper() and line.strip().isalpha():
                break
            
            if line.startswith("Defn: ") or isNumberedDef(line):
                x = f.readline()
                while (x != "\n" and x != "" and not isNumberedDef(x)):
                    line += x
                    x = f.readline()
                    index += 1
                line = line.replace("\n", " ")
            
                if line.startswith("Defn: "):
                    line = line[len("Defn: "):]
                elif isNumberedDef(line):
                    line = line.split(". ", 1)[1]
                if ". " in line: 
                    line = line.split(". ")[0] + "."
                definition.append(line.strip())
                line = x
                continue
        line = f.readline()
        index += 1
    f.close()
    if definition == []:
        if word.endswith("ning"):
            word = word[:-4]
            return getMeaning(word)
        if word.endswith("ing"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("ing"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("ed"):
            word = word[:-2]
            return getMeaning(word)
        if word.endswith("ly"):
            word = word[:-2]
            return getMeaning(word)
        if word.endswith("ness"):
            word = word[:-4]
            return getMeaning(word)
        if word.endswith("s"):
            word = word[:-1]
            return getMeaning(word)
        if  word.endswith("ment"):
            word = word[:-4]
            return getMeaning(word)
        if word.endswith("ion"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("er"):
            word = word[:-2]
            return getMeaning(word)
        if word.endswith("est"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("ful"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("able"):
            word = word[:-4]
            return getMeaning(word)
        if word.endswith("ible"):
            word = word[:-4]
            return getMeaning(word)
        if word.endswith("ity"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("ous"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("ic"):
            word = word[:-2]
            return getMeaning(word)
        if word.endswith("ive"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("al"):
            word = word[:-2]
            return getMeaning(word)
        if word.endswith("ish"):
            word = word[:-3]
            return getMeaning(word)
        if word.endswith("ies"):
            word = word[:-3] + "y"
            return getMeaning(word)
    return definition, anchor
                

def getPronounciation(word, anchor):
    result = ipa.convert(word.strip(".,!?;:\"'()[]“”‘’").lower())
    if result:
        return f"/{result}/"
    return "Pronunciation Not Found"
    """
    f = gzip.open(dictionaryPath, "rt")
    if anchor is None:
        f.close()
        return "Pronunciation Not Found"
    for index, line in enumerate(f):
        if index == anchor + 1:
            line = line.strip()
            for i, char in enumerate(line):
                if char == "," or char == "(" or char == ":" or char == ".":
                    line = line.lower()
                    line = line[:i]
                    line = line.strip()
                    
                    break
            line = line.replace("*", "* ")
            line = line.replace('"', '" ')
            line = line.replace("`", "` ")

            x = line.split()
            result = []
            for s in x:
                if s.endswith('"'):
                    result.append(s[:-1].upper())
                elif s.endswith("`"):
                    result.append(s[:-1].capitalize())
                elif s.endswith("*"):
                    result.append(s[:-1] + "")
                else:
                    result.append(s)
            line = "-".join(result)
            
            pron = line
            f.close()
            return pron
    """ #bro i did allat for a library to be able to do it better
def getSynonyms(word):
    word = word.strip(".,!?;:\"'()[]“”‘’").lower()
    f = gzip.open(thesaurusPath, "rt")
    for line in f:
        line = line.strip().split(",")
        if line[0] == word:
            synonyms = []
            for s in line[1:]:
                if s.islower() and " " not in s:
                    synonyms.append(s)
            f.close()
            random.shuffle(synonyms)
            #synonyms.sort(key = len)
            synonyms = synonyms[:5]
            synonyms = ", ".join(synonyms)
            return synonyms
    f.close()
    if word.endswith("ning"):
        word = word[:-4]
        return getSynonyms(word)
    if word.endswith("ing"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("ing"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("ed"):
        word = word[:-2]
        return getSynonyms(word)
    if word.endswith("ly"):
        word = word[:-2]
        return getSynonyms(word)
    if word.endswith("ness"):
        word = word[:-4]
        return getSynonyms(word)
    if word.endswith("s"):
        word = word[:-1]
        return getSynonyms(word)
    
    if  word.endswith("ment"):
        word = word[:-4]
        return getSynonyms(word)
    if word.endswith("ion"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("er"):
        word = word[:-2]
        return getSynonyms(word)
    if word.endswith("est"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("ful"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("able"):
        word = word[:-4]
        return getSynonyms(word)
    if word.endswith("ible"):
        word = word[:-4]
        return getSynonyms(word)
    if word.endswith("ity"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("ous"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("ic"):
        word = word[:-2]
        return getSynonyms(word)
    if word.endswith("ive"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("al"):
        word = word[:-2]
        return getSynonyms(word)
    if word.endswith("ish"):
        word = word[:-3]
        return getSynonyms(word)
    if word.endswith("ies"):
        word = word[:-3] + "y"
        return getSynonyms(word)
    return "No synonyms found"
def getSyns(word):
    wordNew = word.strip(".,!?;:\"()[]""''").lower()
    returned = api.words(rel_syn=wordNew, max = 10)
    if not returned:
        returned = api.words(ml = wordNew, max = 10)
    return ", ".join([item['word'] for item in returned[:5]] if returned else [])
def formatParams(word, online):
    
    
    params = []
    wifi = "Active : TRUE" in subprocess.getoutput("ipconfig getsummary en0")
    if online and wifi:
        definition, anchor = getDef(word)
        synonyms = getSyns(word)
        if definition == None or definition == []:
            definition, anchor = getMeaning(word)
            synonyms = getSynonyms(word)
    else:
        definition, anchor = getMeaning(word)
        synonyms = getSynonyms(word)
        if (definition == None or definition == []) and wifi:
            definition, anchor = getDef(word)
            synonyms = getSyns(word)
    if not definition:
        definition = ["No definition found"]
    definition = [d.strip() for d in definition]
    pronunciation = getPronounciation(word,anchor)
    
    
    params.append(definition)
    params.append(synonyms)
    params.append(pronunciation)
    return params




    
            
