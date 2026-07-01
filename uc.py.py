print("Welcome to Unit Converter")
#name
name = input("Enter your name: ")
print("Hello", name)
# menu
print("Unit Converter")
print("Choose the conversion you want to perform:")
print("1. Celsius to Fahrenheit")
print("2. Kilometer to Miles")
print("3. Kg to Pounds")
#user choice
choice = input("Choose option (1/2/3): ")
print(choice)

if choice == "1":
    print("You selected Celsius to Fahrenheit")
    celsius = float(input("Enter Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Fahrenheit:", fahrenheit)

elif choice == "2":
    kilometers = float(input("Enter kilometers: "))
    miles = kilometers * 0.621371
    print("Miles:", miles)
    
elif choice == "3":
    kg = float(input("Enter kilograms: "))
    pounds = kg * 2.20462
    print("Pounds:", pounds)
else:
    print("Invalid choice. Please select a valid option.")

print("Thank you for using the Unit Converter!")