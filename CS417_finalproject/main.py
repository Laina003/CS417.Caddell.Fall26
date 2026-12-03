from shopping_system import *

store = Store("Online Shopping Store")

books = Books("Books", 17)
music = Music("Music", 42)
software = Software("Software", 83)
video = Video("Video", 29)

store.addDepartment(books)
store.addDepartment(music)
store.addDepartment(software)
store.addDepartment(video)

# Book
books.addItem(books.createItem("The Hunger Games", 585, 18.99))
books.addItem(books.createItem("Harry Potter", 122, 22.50))

# Music
music.addItem(music.createItem("Blonde", 750, 19.99))
music.addItem(music.createItem("Scorpion", 382, 24.50))

# Software
software.addItem(software.createItem("Canva", 930, 14.99))
software.addItem(software.createItem("Microsoft Word", 457, 32.75))

# Movies
video.addItem(video.createItem("Twilight", 260, 12.99))
video.addItem(video.createItem("The Notebook", 835, 16.50))

print("Welcome to the Online Shopping Store!")

name = input("Enter your name: ")
customer = Customer(name)
store.enter(customer)

print(f"Welcome, {customer.name}!")

while True:
    print("\nShopping Menu")
    print("1. View departments")
    print("2. Enter department")
    print("3. View shopping cart")
    print("4. View wish list")
    print("5. Checkout and exit")
    print("6. Subscribe to notifications")
    print("7. Test notifications")
    print("8. Purchase product bundle")

    choice = input("Enter your choice: ")

    if choice == "1":
        for department in store.departments():
            print(department.departmentID, department.name)

    elif choice == "2":
        for department in store.departments():
            print(department.departmentID, department.name)

        departmentID = input("Enter department ID: ")

        for department in store.departments():
            if str(department.departmentID) == departmentID:

                if customer.department is not None:
                    customer.department.exit(customer)

                department.enter(customer)

                print(f"\nWelcome to {department.name}")

                for item in department.items():
                    print(item.itemID, item)

                itemID = input("Enter product ID: ")

                for item in department.items():
                    if str(item.itemID) == itemID:

                        print("1. Add to shopping cart")
                        print("2. Add to wish list")

                        action = input("Enter your choice: ")

                        if action == "1":
                            customer.shoppingCart.addItem(item)
                            print("Added to shopping cart!")

                        elif action == "2":
                            customer.wishList.addItem(item)
                            print("Added to wish list!")

    elif choice == "3":
        print("\nShopping Cart:")

        for item in customer.shoppingCart:
            print(item)

    elif choice == "4":
        print("\nWish List:")

        for item in customer.wishList:
            print(item)

    elif choice == "5":
        total = sum(item.price for item in customer.shoppingCart)

        print(f"Your total is ${total:.2f}")
        print("1. Credit card")
        print("2. Cash")

        payment = input("Select payment method: ")

        if payment == "1":
            checkout = Checkout(CreditCardPayment())

        elif payment == "2":
            checkout = Checkout(CashPayment())

        else:
            print("Invalid payment method.")
            continue

        print(checkout.checkout(customer.shoppingCart))

        store.exit(customer)
        print("Thank you for shopping!")
        break

    elif choice == "6":
        if customer.department is not None:
            department = customer.department
            department.addObserver(customer)

            print("Subscribed to new product notifications!")

            for item in department.items():
                print(item.itemID, item)

            itemID = input("Enter product ID for price notifications: ")

            for item in department.items():
                if str(item.itemID) == itemID:
                    department.addPriceObserver(customer, item)
                    print("Subscribed to price notifications!")
                    break
            else:
                print("Product not found.")

        else:
            print("Enter a department first.")

    elif choice == "7":
        if customer.department is not None:
            department = customer.department

            newID = max(
                item.itemID
                for dept in store.departments()
                for item in dept.items()
            ) + 1

            newItem = department.createItem(
                "New Product", newID, 25.00
            )

            department.addItem(newItem)

            for item in department.items():
                if item.price >= 2.00:
                    department.reducePrice(item, item.price - 2.00)

        else:
            print("Enter a department first.")
            
    elif choice == "8":
        if customer.department is not None:
            department = customer.department

            bundle = ItemBundle(
                department.name + " Bundle",
                department.departmentID
            )

            for item in department.items():
                print(item.itemID, item)

            selected = input("Enter product IDs separated by spaces: ")

            for item in department.items():
                if str(item.itemID) in selected.split():
                    bundle.addItem(item)

            if bundle._items:
                customer.shoppingCart.addItem(bundle)
                print("Bundle added to shopping cart!")
                print(bundle)
            else:
                print("No valid products selected.")

        else:
            print("Enter a department first.")

    else:
        print("Invalid choice. Try again.")
