import unittest
from shopping_system import *


class TestShoppingSystem(unittest.TestCase):

    def test_singleton(self):
        store1 = Store("Online Store")
        store2 = Store("Online Store")
        self.assertIs(store1, store2)

    def test_abstract_factory(self):
        factory = ShoppingFactory()
        self.assertIsInstance(
            factory.createShoppingCart(), ShoppingCart
        )
        self.assertIsInstance(
            factory.createWishList(), WishList
        )

    def test_factory_method(self):
        books = Books("Books", 17)
        item = books.createItem("Harry Potter", 122, 22.50)

        self.assertEqual(item.name, "Harry Potter")
        self.assertEqual(item.departmentID, 17)
        self.assertEqual(item.price, 22.50)

    def test_iterator(self):
        cart = ShoppingCart()
        item = Item("Twilight", 260, 29, 12.99)

        cart.addItem(item)
        self.assertEqual(list(cart), [item])

    def test_observer(self):
        books = Books("Books", 17)
        customer = Customer("Test Customer")

        messages = []
        customer.update = messages.append

        books.addObserver(customer)

        item = books.createItem("Harry Potter", 122, 22.50)
        books.addItem(item)

        self.assertIn(
            "New item available: Harry Potter", messages
        )

        books.addPriceObserver(customer, item)
        books.reducePrice(item, 20.00)

        self.assertIn(
            "Harry Potter is now $20.00", messages
        )

    def test_composite(self):
        bundle = ItemBundle("Books Bundle", 17)

        item1 = Item("The Hunger Games", 585, 17, 18.99)
        item2 = Item("Harry Potter", 122, 17, 22.50)

        bundle.addItem(item1)
        bundle.addItem(item2)

        self.assertAlmostEqual(bundle.price, 41.49)

    def test_strategy(self):
        cart = ShoppingCart()
        cart.addItem(Item("Harry Potter", 122, 17, 22.50))

        checkout = Checkout(CreditCardPayment())

        self.assertEqual(
            checkout.checkout(cart),
            "Paid $22.50 using credit card."
        )


if __name__ == "__main__":
    unittest.main()
