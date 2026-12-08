#RightTriangles.py

"""This program will read 3 integers from the user and then determines
whether they could be the sides of a right triangle."""

print("Input three postive integers representing sides of a triangle.")
        

side_1 = int(input("Side 1: "))

side_2 = int(input("Side 2: "))

side_3 = int(input("Side 3: "))



if side_1 <= 0:
    print("Error: Side 1 must be positive!")
    
elif side_2 <= 0:
    print("Error: Side 2 must be positive!")
    
elif side_3 <= 0:
    print("Error: Side 3 must be positive!")
    
    
    
else:
    
    if (side_1 * side_1) + (side_2 * side_2) == (side_3 * side_3):
        print(side_1, ",", side_2, ", and", side_3 + "could be sides of a right triangle." )
    
    elif (side_1 * side_1) + (side_3 * side_3) == (side_2 * side_2):
        print(side_1, ",", side_2, ", and", side_3, "could be sides of a right triangle.")
    
    elif (side_2 * side_2) + (side_3 * side_3) == (side_1 * side_1):
        print(side_1, ",", side_2, ", and", side_3, "could be sides of a right triangle.")

    else:
        print(side_1, ",", side_2, ", and", side_3, "could NOT be sides of a right triangle.")
    
    