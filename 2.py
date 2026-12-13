sentence = input("Enter a sentence: ")

counts = {}
word = ""

for ch in sentence + " ":
    if ch == " ":
        if word != "":
            counts[word] = counts.get(word, 0) + 1
            word = ""
    else:
        word = word + ch

for w in counts:
    print(w, "->", counts[w])