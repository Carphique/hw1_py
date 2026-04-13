import time

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"\nЧас виконання: {end_time - start_time:.6f} секунд")
        return result

    return wrapper


@timer_decorator
def get_even_numbers(start=0, end=100000):
    return [num for num in range(start, end + 1) if num % 2 == 0]

if __name__ == "__main__":
    lower_bound = 0
    upper_bound = 100000

    print(f"Пошук парних чисел від {lower_bound} до {upper_bound}...")
    even_list = get_even_numbers(lower_bound, upper_bound)

    print(f"Знайдено чисел: {len(even_list)}")
    print("Перші 10 чисел:", even_list[:10])