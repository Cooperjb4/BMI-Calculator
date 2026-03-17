def height_conversion(feet, inches):
    height = (feet*12)+inches
    height_converted = float(height) * 0.025
    return height_converted

def weight_conversion(weight):
    weight_converted = weight * 0.45
    return weight_converted

def bmi_calculation(height_converted, weight_converted):
    bmi = round(weight_converted / (height_converted*height_converted),1)
    return bmi

def categorize_bmi(bmi):
    if bmi < 18.5:
        category = "Underweight"
    elif 18.6 <= bmi <=24.9:
        category = "Normal Weight"
    elif 25 <= bmi <=29.9:
        category = "Overweight"
    else:
        category = "Obese"
    return category


if __name__ == "__main__":
    print("Welcome to BMI calculator.")
    print("It will ask you to input your height then weight.")
    print("First it will ask for feet then after it will ask for inches.")

    feet = float(input("Feet: "))
    inches = float(input("Inches: "))

    height_converted = height_conversion(feet, inches)

    print("Next input your weight in pounds.")

    weight = float(input("Pounds: "))

    weight_converted = weight_conversion(weight)

    bmi = bmi_calculation(height_converted, weight_converted)

    category = categorize_bmi(bmi)

    print("BMI:", bmi, "\nCategory: ", category)