#BaseConverter.py

"""this program will ask then user what number they want converted
and what base they want it converted to."""

def BaseConverter(number, base):
    if base < 2 or base > 9:
        return "Error: This program only converts to bases 2, 3, 4, 5, 6, 7, 8, and 9."
    
    if number == 0:
        return "0"
    
    result = ""
    
    while number > 0:
        remainder = number % base
        result = str(remainder) + result
        number = number // base
        
    return result

num = int(input("What number do you want converted? "))
b = int(input("What base do you want it converted to? "))

output = BaseConverter(num, b)

if "Error" in output:
    print(output)
else:
    print(num, "converted to base", b, "is:", output)
    