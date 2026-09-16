def countCharacters(text):
    count = 0

    for character in text:
        count = count + 1

    return count


def main():
    text = input("Enter a string: ")

    count = countCharacters(text)

    print("String:", text)
    print("Number of characters:", count)


if __name__ == "__main__":
    main()
