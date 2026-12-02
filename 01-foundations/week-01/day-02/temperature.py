temperature = input("Enter temperature in Celsius: ")
temperature = float(temperature)

if temperature > 40:
    print("Warning: High temperature")
elif temperature >= 30:
    print("moderate temperature") 
else:
    print("normal temperature")
    