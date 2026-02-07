# Temperature Converter Program

print("🌡️ Temperature Converter")
print("Convert between Celsius, Fahrenheit, and Kelvin")
print("-" * 40)

temp = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C / F / K): ").strip().upper()

if unit == "C":
    fahrenheit = (temp * 9/5) + 32
    kelvin = temp + 273.15
    print(f"\nCelsius: {temp} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin: {kelvin:.2f} K")

elif unit == "F":
    celsius = (temp - 32) * 5/9
    kelvin = celsius + 273.15
    print(f"\nFahrenheit: {temp} °F")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Kelvin: {kelvin:.2f} K")

elif unit == "K":
    celsius = temp - 273.15
    fahrenheit = (celsius * 9/5) + 32
    print(f"\nKelvin: {temp} K")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")

else:
    print("\n❌ Invalid unit! Please enter C, F, or K.")
# Temperature Converter Program

print("🌡️ Temperature Converter")
print("Convert between Celsius, Fahrenheit, and Kelvin")
print("-" * 40)

temp = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C / F / K): ").strip().upper()

if unit == "C":
    fahrenheit = (temp * 9/5) + 32
    kelvin = temp + 273.15
    print(f"\nCelsius: {temp} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin: {kelvin:.2f} K")

elif unit == "F":
    celsius = (temp - 32) * 5/9
    kelvin = celsius + 273.15
    print(f"\nFahrenheit: {temp} °F")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Kelvin: {kelvin:.2f} K")

elif unit == "K":
    celsius = temp - 273.15
    fahrenheit = (celsius * 9/5) + 32
    print(f"\nKelvin: {temp} K")
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")

else:
    print("\n❌ Invalid unit! Please enter C, F, or K.")
