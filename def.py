import gzip
global params

def getMeaning(word):
    word = word.upper()
    f = gzip.open("dictionary.txt.gz", "rt")
    anchor = None
    lookForDef = False
    for index, line in enumerate(f):
        if line.strip() == word:
            anchor = index
            print(anchor)
            lookForDef = True
        if lookForDef:
            if line.startswith("Defn: ") or (line.startswith("1. ") and line[3] != "("):
                x = f.readline()
                while (x != "\n" and x != "" and not x.startswith("2. ")):
                    line += x
                    x = f.readline()
                line = line.replace("\n", " ")
                lookForDef = False
                print(index)
                if line.startswith("Defn: "):
                    line = line[len("Defn: "):]
                elif line.startswith("1. ") and line[3] != "(":
                    line = line[3:]
                f.close()
                definition = line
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
def formatParams(word):
    params = []
    definition, anchor = getMeaning(word)
    if definition[-1] == " ":
        definition = definition[:-1]
    pronunciation = getPronounciation(anchor)
    params.append(definition)
    params.append(pronunciation)
    return params
print(formatParams("indian"))

    
            
