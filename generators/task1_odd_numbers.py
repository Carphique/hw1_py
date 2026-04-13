def get_odd_numbers(start, end):
    for num in range(start, end + 1):
        if num % 2 != 0:
            yield num

print("Непарні числа в діапазоні 1-10:")
for odd in get_odd_numbers(1, 10):
    print(odd, end=" ")