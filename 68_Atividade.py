def celsius_para_fahrenheit(c):
    return (9 * c + 160) / 5

temp_c1 = float(input("Digite a primeira temperatura em Celsius: "))
temp_c2 = float(input("Digite a segunda temperatura em Celsius: "))

temp_f1 = celsius_para_fahrenheit(temp_c1)
temp_f2 = celsius_para_fahrenheit(temp_c2)

print(f"\n{temp_c1:.1f}°C equivale a {temp_f1:.2f}°F")
print(f"{temp_c2:.1f}°C equivale a {temp_f2:.2f}°F")