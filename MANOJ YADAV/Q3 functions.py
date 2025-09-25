#largest of three
n1 = int(input("enter first number"))
n2 = int(input("enter second number"))
n3 = int(input("enter third number"))
def largest_of_three(a,b,c):
    if a >= b and a >= c:
        return a
    elif b >= c and b >= c:
        return b
    else:
        return c
    print(largest_of_three(n1,n2,n3))
    