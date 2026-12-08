class Mortgage:

    def __init__(self, principal, annual_rate, years):

        self.principal = principal
        self.annual_rate = annual_rate

        self.monthly_rate = (annual_rate / 100) / 12

        self.months = years * 12

        self.balance = principal

        self.total_interest_paid = 0

        self.monthly_payment = self.calculate_payment(
            principal,
            self.monthly_rate,
            self.months
        )

    def calculate_payment(self, principal, rate, months):

        if rate == 0:
            return principal / months

        factor = (1 + rate) ** months

        payment = (
            principal * rate * factor
        ) / (factor - 1)

        return payment

    def make_payment(self):

        interest = self.balance * self.monthly_rate

        principal_paid = self.monthly_payment - interest

        principal_paid = min(principal_paid, self.balance)

        actual_payment = interest + principal_paid

        self.balance -= principal_paid

        self.total_interest_paid += interest

        return actual_payment

    def display(self):

        print("Principal:", self.principal)
        print("Annual Rate:", self.annual_rate, "%")
        print("Loan Duration:", self.months, "months")
        print("Monthly EMI:", round(self.monthly_payment, 2))
        print("Remaining Balance:", round(self.balance, 2))


# Creating Mortgage Object

loan = Mortgage(300000, 6, 20)

loan.display()

print("\nMaking First Payment")

loan.make_payment()

loan.display()