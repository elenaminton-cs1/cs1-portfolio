##Paycheck.py

"""This program will read your number of hours and your hourly rate then output your pay."""

hours = float(input("How many hours did you work this week? "))
rate = float(input("What is your hour rate? "))

if hours < 0:
    print("Error: You cannot enter a negative number.")
    
if rate < 0:
    print("Error: You cannot enter a negative number.")

if hours >= 0:
    
    if rate >= 0:
        
        if hours <= 40:
            total = hours * rate
            print("Your paycheck before deduction will be:$",total)
            
        if hours > 40:
            pay = 40 * rate
            hours2 = hours - 40
            pay2 = hours2 * (rate * 1.5)
            total = pay + pay2
            print("Your paycheck before deduction will be:$",total)
            
            
        


