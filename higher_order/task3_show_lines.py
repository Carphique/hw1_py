def horizontal_line(symbol, length=10):
    print(symbol * length)

def vertical_line(symbol, length=5):
    for _ in range(length):
        print(symbol)

def show_line(symbol, function_to_call):
    function_to_call(symbol)

print("Малюємо горизонтальну лінію:")
show_line("-", horizontal_line)

print("\nМалюємо вертикальну лінію:")
show_line("|", vertical_line)