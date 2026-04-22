print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
numbers= [13,80,8,59,82,35,40]

angkaGenap = []
angkaGanjil = []

for numbers in numbers:
    if numbers % 2 == 0:
        angkaGenap.append(numbers)
    else:
        angkaGanjil.append(numbers)

print("angkaGenap", angkaGenap)
print("angkaGanjil", angkaGanjil)
