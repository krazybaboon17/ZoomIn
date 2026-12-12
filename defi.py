import gzip
import random
global params

def isNumberedDef(str):
    if ". " not in str:
        return False
    start, rest = str.split(". ", 1)
    return start.isdigit() and (not rest or rest[0] != "(")
def getMeaning(word):
    word = word.upper()
    f = gzip.open("dictionary.txt.gz", "rt")
    anchor = 0
    definition = []
    lookForDef = False
    line = f.readline()
    index = 0
    while line != "":
        if line.strip() == word and not lookForDef:
            anchor = index
            print(anchor)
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
                print(index)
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
    return definition, anchor
                

def getPronounciation(anchor):
    
    f = gzip.open("dictionary.txt.gz", "rt")
    for index, line in enumerate(f):
        if index == anchor + 1:
            line = line.strip()
            for i, char in enumerate(line):
                if char == "," or char == "(" or char == ":" or char == ".":
                    line = line.lower()
                    line = line[:i]
                    line = line.strip()
                    print(line)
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
            print(line)
            pron = line
            f.close()
            return pron
def getSynonyms(word):
    word = word.lower()
    if len(word) > 4 and "ing" == word[-3:]:
        word = word[:-3]
    elif len(word) > 4 and "ed" == word[-2:]:
        word = word[:-2]
    f = gzip.open("thesaurus.txt.gz", "rt")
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
def formatParams(word):
    params = []
    definition, anchor = getMeaning(word)
    definition = [d.strip() for d in definition]
    pronunciation = getPronounciation(anchor)
    synonyms = getSynonyms(word)
    
    params.append(definition)
    params.append(pronunciation)
    params.append(synonyms)
    return params
print(formatParams("House"))

    
            
