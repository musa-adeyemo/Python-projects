# Temperature Converter

c = float(input("Provie the temperature in Celsius:"))
f = (c * 9/5) + 32
k = c + 273.15

print(f"Your temperature in degree fahrenheit is {round(f,2)}")
print(f"Your temperature in kelvin is {round(k,2)}k")