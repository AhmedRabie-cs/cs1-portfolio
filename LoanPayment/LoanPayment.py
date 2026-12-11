#LoanPayment.py



"""This program prompts the user for a loan amount, annual interest rate, and number of loan years,
and then sned to the function loan_payement"""




def loan_payement(P, i, t):
    R = (P*(i / 12)) / (1 - (1 + i / 12) ** ((-12) * (t)))
    return R

principal = int(input("Enter the loan amount:"))

rate = float(input("Enter the annual rate as decimal:"))

years = int(input("Enter the number of years of the loan:"))

print()

print(f"The monthly payment will be ${loan_payement(principal, rate, years):.2f}")
monthly_payment = loan_payement(principal, rate, years)

S = (loan_payement(principal, rate, years)) * 12 * years
I = S - principal

print(f"The total payments over {years} years will be ${S:.2f}")

print(f"The total interest paid over {years} years will be ${I:.2f}")

print()
print("Loan Amorization Table:")
print()
print("Month \t\tInterest payement \t\tPrincipal Payement \t\tRemaining balance")

remaining = principal

for month in range(1, years * 12 + 1 ):
    interest = remaining * (rate) * (1 / 12)
    P_payment = monthly_payment - interest
    remaining -= P_payment
    print(month, "\t\t\t", end="")
    print(round(interest, 2), "\t\t\t\t", end="")
    print(round(P_payment, 2), "\t\t\t", end="")
    print(round(remaining, 2), "\t\t", end="")
    print()

    
    
    
    
    
    
    
    