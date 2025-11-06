numbers = [10,20,20,30,40,50,50,60]
unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Input:", numbers)
print("Output:", unique_numbers)