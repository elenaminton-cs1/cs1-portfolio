##LoanPayment.py

"""This program write a function that recieves the loan principal, annual interest rate, number of years
and returns the monthly loan payment."""



def loan_payment(P, i, t):
    payment = P * (i / 12) / (1 - (1 + i / 12)**(-12 * t))
    return payment


loan_amount = float(input("Enter the loan amount: "))
rate = float(input("Enter annual rate as a decimal: "))
years = int(input("Enter the number of years of the loan: "))


payment = loan_payment(loan_amount, rate, years)


total_paid = payment * 12 * years
total_int = total_paid - loan_amount


print()
print("The monthly payment will be $" + format(payment, ".2f"))
print("The total payments over " + str(years) + " years will be $" + format(total_paid, ".2f"))
print("The total interest paid over " + str(years) + " years will be $" + format(total_int, ".2f"))

print()
print("Loan Amortization Table:")
print()
print("Month\tInterest payment\tPrincipal Payment\tRemaining Balance")

balance = loan_amount
num_months = years * 12

for m in range(1, num_months + 1):
    interest = (1 / 12) * rate * balance
    principal = payment - interest
    balance = balance - principal
    
    
    if m == num_months:
        balance = 0.00
        
    print(str(m) + "\t\t\t" + format(interest, ".2f") + "\t\t\t\t" + format(principal, ".2f") + "\t\t\t\t" + format(balance, ".2f"))