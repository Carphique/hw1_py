def get_out_of_range(data_list, low, high):
    for item in data_list:
        if item < low or item > high:
            yield item

numbers = [1, 5, 10, 15, 20, 25]
print("\nЗначення поза діапазоном 10-20:")
for val in get_out_of_range(numbers, 10, 20):
    print(val, end=" ")