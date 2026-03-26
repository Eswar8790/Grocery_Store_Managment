# -------------------- Base Class --------------------
class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name


# -------------------- Derived Classes --------------------
class Customer(User):
    def __init__(self, user_id, name, email):
        super().__init__(user_id, name)
        self.email = email


class Admin(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name)


# -------------------- Product Class --------------------
class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity


# -------------------- Polymorphism: Payment --------------------
class Payment:
    def pay(self, amount):
        pass


class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash")


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Card")


class UPIPayment(Payment):
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")


# -------------------- Polymorphism: Discount --------------------
class Discount:
    def apply_discount(self, amount):
        return amount


class FestivalDiscount(Discount):
    def apply_discount(self, amount):
        return amount * 0.9  # 10% off


class MemberDiscount(Discount):
    def apply_discount(self, amount):
        return amount * 0.8  # 20% off


# -------------------- Sale Class --------------------
class Sale:
    def __init__(self, sale_id, customer_id, product_id, quantity, total_price):
        self.sale_id = sale_id
        self.customer_id = customer_id
        self.product_id = product_id
        self.quantity = quantity
        self.total_price = total_price


# -------------------- Main System --------------------
class GroceryStore:
    def __init__(self):
        self.products = {}
        self.customers = {}
        self.sales = {}
        self.next_product_id = 1
        self.next_customer_id = 1
        self.next_sale_id = 1

    # -------- Inventory --------
    def add_product(self, name, price, quantity):
        product = Product(self.next_product_id, name, price, quantity)
        self.products[self.next_product_id] = product
        self.next_product_id += 1
        print(f"Product added: {name}")

    def view_products(self):
        print("\nProducts:")
        for p in self.products.values():
            print(f"ID:{p.product_id}, Name:{p.name}, Price:₹{p.price}, Qty:{p.quantity}")

    # -------- Customer --------
    def add_customer(self, name, email):
        customer = Customer(self.next_customer_id, name, email)
        self.customers[self.next_customer_id] = customer
        self.next_customer_id += 1
        print(f"Customer added: {name}")

    def view_customers(self):
        print("\nCustomers:")
        for c in self.customers.values():
            print(f"ID:{c.user_id}, Name:{c.name}, Email:{c.email}")

    # -------- Sale (Uses Polymorphism) --------
    def record_sale(self, customer_id, product_id, quantity, payment_method, discount_strategy):
        if customer_id not in self.customers or product_id not in self.products:
            print("Invalid IDs")
            return

        product = self.products[product_id]

        if quantity <= 0 or product.quantity < quantity:
            print("Invalid or insufficient quantity")
            return

        total_price = product.price * quantity

        # Apply discount (Polymorphism)
        total_price = discount_strategy.apply_discount(total_price)

        # Process payment (Polymorphism)
        payment_method.pay(total_price)

        # Update inventory
        product.quantity -= quantity

        sale = Sale(self.next_sale_id, customer_id, product_id, quantity, total_price)
        self.sales[self.next_sale_id] = sale
        self.next_sale_id += 1

        print(f"Sale recorded. Final Amount: ₹{total_price}")

    def view_sales(self):
        print("\nSales:")
        for s in self.sales.values():
            print(f"SaleID:{s.sale_id}, CustID:{s.customer_id}, ProdID:{s.product_id}, Qty:{s.quantity}, Amount:₹{s.total_price}")


# -------------------- Main Menu --------------------
def main():
    store = GroceryStore()

    while True:
        print("\n1.Add Product  2.View Products  3.Add Customer  4.View Customers")
        print("5.Record Sale  6.View Sales  7.Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            price = float(input("Price: "))
            qty = int(input("Quantity: "))
            store.add_product(name, price, qty)

        elif choice == "2":
            store.view_products()

        elif choice == "3":
            name = input("Customer Name: ")
            email = input("Email: ")
            store.add_customer(name, email)

        elif choice == "4":
            store.view_customers()

        elif choice == "5":
            cid = int(input("Customer ID: "))
            pid = int(input("Product ID: "))
            qty = int(input("Quantity: "))

            print("Payment: 1.Cash 2.Card 3.UPI")
            p_choice = input("Choose: ")
            if p_choice == "1":
                payment = CashPayment()
            elif p_choice == "2":
                payment = CardPayment()
            else:
                payment = UPIPayment()

            print("Discount: 1.None 2.Festival 3.Member")
            d_choice = input("Choose: ")
            if d_choice == "2":
                discount = FestivalDiscount()
            elif d_choice == "3":
                discount = MemberDiscount()
            else:
                discount = Discount()

            store.record_sale(cid, pid, qty, payment, discount)

        elif choice == "6":
            store.view_sales()

        elif choice == "7":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
