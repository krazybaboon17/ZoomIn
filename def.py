def getMeaning(word):
    word = word.upper()
    f = open("dictionary.txt", "r")
    i = 1
    for line in f:
        if line.startswith(word + ""):
            x = f.readline()
            while (not x.startswith("Defn: ")):
                x = f.readline()
                if x.startswith("Defn: "):
                    break
            x = x[6:]
            print(x)
getMeaning("beaver")