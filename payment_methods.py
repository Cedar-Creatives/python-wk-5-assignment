# Activity 2: Payment Methods Polymorphism 💳

class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError("Subclass must implement this method")

class CreditCard(PaymentMethod):
    def pay(self, amount):
        print(f"💳 Paid ${amount} using Credit Card.")

class PayPal(PaymentMethod):
    def pay(self, amount):
        print(f"🌍 Paid ${amount} via PayPal.")

class Bitcoin(PaymentMethod):
    def pay(self, amount):
        print(f"₿ Paid ${amount} with Bitcoin.")


# Example usage
methods = [CreditCard(), PayPal(), Bitcoin()]

for method in methods:
    method.pay(100)  # Each class prints payment differently
