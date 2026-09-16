import random


def frequencyTable(dnaList):
    n = max([len(dna) for dna in dnaList])

    frequency_matrix = {
        'A': [0] * n,
        'C': [0] * n,
        'G': [0] * n,
        'T': [0] * n
    }

    for dna in dnaList:
        for index, base in enumerate(dna):
            frequency_matrix[base][index] += 1

    return frequency_matrix


def mutateDNA(dna):
    bases = ['A', 'C', 'G', 'T']

    position = random.randint(0, len(dna) - 1)
    newBase = random.choice(bases)

    while newBase == dna[position]:
        newBase = random.choice(bases)

    dna = list(dna)
    dna[position] = newBase

    return ''.join(dna)


def printTable(table):
    print("A:", table['A'])
    print("C:", table['C'])
    print("G:", table['G'])
    print("T:", table['T'])


def main():
    bases = ['A', 'C', 'G', 'T']

    dna = ""

    for i in range(1000):
        dna = dna + random.choice(bases)

    print("ORIGINAL DNA FREQUENCY TABLE")
    printTable(frequencyTable([dna]))

    for i in range(100):
        dna = mutateDNA(dna)

    print()
    print("MUTATED DNA FREQUENCY TABLE")
    printTable(frequencyTable([dna]))


if __name__ == "__main__":
    main()
