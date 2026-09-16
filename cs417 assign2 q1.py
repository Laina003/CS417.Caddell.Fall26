def wordFrequency(words):
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] = frequency[word] + 1
        else:
            frequency[word] = 1

    return frequency


def main():
    file = open("/Users/taelainacaddell/Documents/Assignment1 CS417/declaration.txt", "r")
    declaration = file.read()
    file.close()

    declaration = declaration.replace(",", "")
    declaration = declaration.replace(".", "")
    declaration = declaration.replace(";", "")
    declaration = declaration.replace(":", "")

    words = declaration.split()

    frequency = wordFrequency(words)

    print("WORD FREQUENCY")
    print("----------------")

    for word in frequency:
        print(word, frequency[word])

    rightCount = 0

    if "Right" in frequency:
        rightCount = rightCount + frequency["Right"]

    if "Rights" in frequency:
        rightCount = rightCount + frequency["Rights"]

    print()
    print("Right or Rights appears", rightCount, "times.")


if __name__ == "__main__":
    main()
