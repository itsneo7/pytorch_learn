class Mortgage:
    def __init__(self, principal: float, annual_rate: float, years: int):
        """
        Initialize the Mortgage object.
        
        :param principal: Total loan amount
        :param annual_rate: Annual interest rate as a percentage (e.g., 8.5 for 8.5%)
        :param years: Loan tenure in years
        """
        if principal <= 0 or annual_rate < 0 or years <= 0:
            raise ValueError("Principal and years must be positive, and rate cannot be negative.")
            
        self.principal = principal
        self.annual_rate = annual_rate
        self.years = years
        self.monthly_rate = (annual_rate / 100) / 12
        self.total_months = years * 12

    def monthly_payment(self) -> float:
        """Calculate the fixed monthly EMI / mortgage payment."""
        if self.monthly_rate == 0:
            return self.principal / self.total_months
            
        factor = (1 + self.monthly_rate) ** self.total_months
        emi = self.principal * (self.monthly_rate * factor) / (factor - 1)
        return round(emi, 2)

    def total_payment(self) -> float:
        """Calculate the total amount paid over the entire loan tenure."""
        return round(self.monthly_payment() * self.total_months, 2)

    def total_interest(self) -> float:
        """Calculate the total interest paid over the loan tenure."""
        return round(self.total_payment() - self.principal, 2)

    def generate_schedule(self, limit: int = None) -> list[dict]:
        """
        Generate a month-by-month amortization schedule.
        
        :param limit: Optional limit on the number of months to return
        """
        balance = self.principal
        emi = self.monthly_payment()
        schedule = []
        months_to_calculate = limit if limit else self.total_months

        for month in range(1, min(months_to_calculate, self.total_months) + 1):
            interest_paid = round(balance * self.monthly_rate, 2)
            principal_paid = round(emi - interest_paid, 2)
            
            # Adjust final payment to handle rounding differences
            if balance < principal_paid:
                principal_paid = round(balance, 2)
                
            balance = round(max(0.0, balance - principal_paid), 2)

            schedule.append({
                "Month": month,
                "EMI": emi,
                "Principal": principal_paid,
                "Interest": interest_paid,
                "Remaining_Balance": balance
            })

        return schedule

    def __str__(self) -> str:
        return (
            f"Loan Amount: ₹{self.principal:,.2f} | "
            f"Rate: {self.annual_rate}% | "
            f"Tenure: {self.years} yrs\n"
            f"Monthly EMI: ₹{self.monthly_payment():,.2f} | "
            f"Total Interest: ₹{self.total_interest():,.2f}"
        )


# --- Example Usage ---
if __name__ == "__main__":
    # Example: ₹50,00,000 home loan at 8.5% annual interest for 20 years
    home_loan = Mortgage(principal=5000000, annual_rate=8.5, years=20)
    
    print(home_loan)
    print("\nFirst 3 Months Amortization Schedule:")
    for row in home_loan.generate_schedule(limit=3):
        print(row)
