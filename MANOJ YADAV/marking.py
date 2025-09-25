#marking program
marks = int(input("Enter marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid input! Marks must be between o to 100.")
elif marks < 35:
    print("Fail")
elif marks <= 59:
    print("Pass")
elif marks <=84:
    print("1st Class") 
else:
    print("Distinction")   
