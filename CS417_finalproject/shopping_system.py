

class Item:
    def __init__(self, name, itemID, departmentID, price):
        self.name = name
        self.itemID = itemID
        self.departmentID = departmentID
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"
class ItemList:
    def __init__(self):
        self._items = []

    def addItem(self, item):
        self._items.append(item)

    def removeItem(self, item):
        if item in self._items:
            self._items.remove(item)

    def items(self):
        return self._items

    def __iter__(self):
        return iter(self._items)


class ShoppingCart(ItemList):
    pass


class WishList(ItemList):
    pass

class Customer:
    def __init__(self, name):
        self.name = name
        self.shoppingCart = None
        self.wishList = None
        self.department = None

    def update(self, message):
        print(f"Notification for {self.name}: {message}")

class ItemListFactory:
    def createShoppingCart(self):
        raise NotImplementedError

    def createWishList(self):
        raise NotImplementedError


class ShoppingFactory(ItemListFactory):
    def createShoppingCart(self):
        return ShoppingCart()

    def createWishList(self):
        return WishList()

class Department:
    def __init__(self, name, departmentID):
        self.name = name
        self.departmentID = departmentID
        self._items = []
        self._customers = []
        self.observers = []
        self.priceObservers = {}


    def createItem(self, name, itemID, price):
        raise NotImplementedError

    def enter(self, customer):
        self._customers.append(customer)
        customer.department = self

    def enter(self, customer):
        self._customers.append(customer)
        customer.department = self

    def exit(self, customer):
        if customer in self._customers:
            self._customers.remove(customer)
            customer.department = None

    def customers(self):
        return self._customers

    def items(self):
        return self._items

    def addObserver(self, customer):
        if customer not in self.observers:
            self.observers.append(customer)

    def addPriceObserver(self, customer, item):
        self.priceObservers.setdefault(item.itemID, [])
        if customer not in self.priceObservers[item.itemID]:
            self.priceObservers[item.itemID].append(customer)

    def addItem(self, item):
        self._items.append(item)

        for customer in self.observers:
            customer.update(f"New item available: {item.name}")

    def reducePrice(self, item, newPrice):
        if 0 <= newPrice < item.price:
            item.price = newPrice

            for customer in self.priceObservers.get(item.itemID, []):
                customer.update(
                    f"{item.name} is now ${newPrice:.2f}"
                )

class Books(Department):
    def createItem(self, name, itemID, price):
        return Item(name, itemID, self.departmentID, price)


class Music(Department):
    def createItem(self, name, itemID, price):
        return Item(name, itemID, self.departmentID, price)


class Software(Department):
    def createItem(self, name, itemID, price):
        return Item(name, itemID, self.departmentID, price)


class Video(Department):
    def createItem(self, name, itemID, price):
        return Item(name, itemID, self.departmentID, price)
 #singleton
class Store:
    _instance = None

    def __new__(cls, name):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, name):
        if not hasattr(self, "name"):
            self.name = name
            self._departments = []
            self._customers = []
            self.factory = ShoppingFactory()

    def enter(self, customer):
        customer.shoppingCart = self.getShoppingCart()
        customer.wishList = self.getWishList()
        self._customers.append(customer)

    def exit(self, customer):
        if customer.department is not None:
            customer.department.exit(customer)

        if customer in self._customers:
            self._customers.remove(customer)

    def getShoppingCart(self):
        return self.factory.createShoppingCart()

    def getWishList(self):
        return self.factory.createWishList()

    def customers(self):
        return self._customers

    def departments(self):
        return self._departments

    def addDepartment(self, department):
        self._departments.append(department)
 #comp pattern
class ItemBundle:
    def __init__(self, name, departmentID):
        self.name = name
        self.departmentID = departmentID
        self._items = []

    def addItem(self, item):
        if item.departmentID == self.departmentID:
            self._items.append(item)

    def removeItem(self, item):
        if item in self._items:
            self._items.remove(item)

    @property
    def price(self):
        return sum(item.price for item in self._items)

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

class PaymentStrategy:
    def pay(self, total):
        raise NotImplementedError


class CreditCardPayment(PaymentStrategy):
    def pay(self, total):
        return f"Paid ${total:.2f} using credit card."


class CashPayment(PaymentStrategy):
    def pay(self, total):
        return f"Paid ${total:.2f} using cash."


class Checkout:
    def __init__(self, paymentStrategy):
        self.paymentStrategy = paymentStrategy

    def checkout(self, cart):
        total = sum(item.price for item in cart)
        return self.paymentStrategy.pay(total)
