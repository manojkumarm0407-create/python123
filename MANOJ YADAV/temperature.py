#temperature
temp = input("Enter temperature in Celsius: ")

try:
    temp = float(temp) 

    if temp < 20:
        print("Cold")
    elif temp  <= 35:
        print("Warm")
    else:
        print("Hot")

except:
    print("Please enter a number.")                                     
