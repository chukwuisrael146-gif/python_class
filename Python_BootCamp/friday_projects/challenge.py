rows = 5

for row in range(1, rows + 1):
    spaces = " " * (rows - row)
    xs = "x" * (2 * row - 1)
    print(spaces + xs)
    
names = ["John", " ", "Amanda", 5]
for item in names:
    if isinstance(item, str) and item.strip() != "":
        print(item)
        
temps = [32, 12, 44, 29]

fahrenheit_temps = []

for c in temps:
    f = (9/5) * c + 32
    fahrenheit_temps.append(f)

print(fahrenheit_temps)