def weight_category(weight):
    if weight < 50:
        return "Underweight"
    elif 50 <= weight < 80:
        return "Normal"
    else:
        return "Overweight"

def main():
    try:
        weight = float(input("Enter your weight in kg: "))
        category = weight_category(weight)
        print(f"Your weight category is: {category}")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
