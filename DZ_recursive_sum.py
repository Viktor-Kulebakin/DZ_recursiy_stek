def recursive_sum(arr):
    if not arr:
        return 0
    return arr[0] + recursive_sum(arr[1:])

# Пример использования:
my_list = [1, 2, 3, 4, 5]
print(recursive_sum(my_list))

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n-2)

print(fibonacci(6))