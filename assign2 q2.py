import sys


def main():
    month = sys.argv[1]
    firstDay = sys.argv[2]

    days = 31

    if month == "April" or month == "June" or month == "September" or month == "November":
        days = 30
    elif month == "February":
        days = 28

    if firstDay == "Sunday":
        start = 0
    elif firstDay == "Monday":
        start = 1
    elif firstDay == "Tuesday":
        start = 2
    elif firstDay == "Wednesday":
        start = 3
    elif firstDay == "Thursday":
        start = 4
    elif firstDay == "Friday":
        start = 5
    else:
        start = 6

    print()
    print(month)
    print("Sun Mon Tue Wed Thu Fri Sat")

    for i in range(start):
        print("    ", end="")

    dayOfWeek = start

    for day in range(1, days + 1):
        print(format(day, "3d"), end=" ")

        dayOfWeek = dayOfWeek + 1

        if dayOfWeek == 7:
            print()
            dayOfWeek = 0

    print()


if __name__ == "__main__":
    main()
