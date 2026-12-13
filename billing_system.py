
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity

class Bill:
    def __init__(self, tax_rate=5):
        self.products = []
        self.tax_rate = tax_rate

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        subtotal = sum(p.total_price() for p in self.products)
        tax = subtotal * self.tax_rate / 100
        return subtotal, tax, subtotal + tax

    def display_bill(self):
        print("\n------------- BILL -------------")
        print(f"{'Product':<15}{'Price':>8}{'Qty':>6}{'Total':>10}")
        print("--------------------------------")

        for p in self.products:
            print(f"{p.name:<15}{p.price:>8.2f}{p.quantity:>6}{p.total_price():>10.2f}")

        subtotal, tax, total = self.calculate_total()

        print("--------------------------------")
        print(f"Subtotal: Rs. {subtotal:.2f}")
        print(f"Tax ({self.tax_rate}%): Rs. {tax:.2f}")
        print(f"Grand Total: Rs. {total:.2f}")
        print("--------------------------------")

bill = Bill(tax_rate=5)

while True:
    name = input("Enter product name (or done): ")

    if name.lower() == "done":
        break

    try:
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))

        if price < 0 or quantity <= 0:
            print("Invalid price or quantity")
            continue

        product = Product(name, price, quantity)
        bill.add_product(product)

    except ValueError:
        print("Enter valid price and quantity")

bill.display_bill()