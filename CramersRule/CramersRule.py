#CramersRule.py

"""This program uses Cramer's Rule to find the solution of 
a system of three linear equations in three variables."""




def det3(array):
    a = array[0][0]
    b = array[0][1]
    c = array[0][2]
    d = array[1][0]
    e = array[1][1]
    f = array[1][2]
    g = array[2][0]
    h = array[2][1]
    i = array[2][2]

    answer = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)

    return answer


print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of 3 linear equations as four integers separated by space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4.")

print("Enter equation 1: ", end="")
eq1 = input().split()

print("Enter equation 2: ", end="")
eq2 = input().split()

print("Enter equation 3: ", end="")
eq3 = input().split()

for i in range(4):
    eq1[i] = int(eq1[i])
    eq2[i] = int(eq2[i])
    eq3[i] = int(eq3[i])

A = [
    [eq1[0], eq1[1], eq1[2]],
    [eq2[0], eq2[1], eq2[2]],
    [eq3[0], eq3[1], eq3[2]]
]

B1 = [
    [eq1[3], eq1[1], eq1[2]],
    [eq2[3], eq2[1], eq2[2]],
    [eq3[3], eq3[1], eq3[2]]
]

B2 = [
    [eq1[0], eq1[3], eq1[2]],
    [eq2[0], eq2[3], eq2[2]],
    [eq3[0], eq3[3], eq3[2]]
]

B3 = [
    [eq1[0], eq1[1], eq1[3]],
    [eq2[0], eq2[1], eq2[3]],
    [eq3[0], eq3[1], eq3[3]]
]

detA = det3(A)
detB1 = det3(B1)
detB2 = det3(B2)
detB3 = det3(B3)

if detA == 0:
    print("The system does not have a unique solution because the determinant is 0.")
else:
    x = detB1 / detA
    y = detB2 / detA
    z = detB3 / detA

    print("The system has unique solution (" + str(x) + ", " + str(y) + ", " + str(z) + ")")
