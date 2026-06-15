def binary_search(arr, target, start=0, end=None):
    # При первом вызове устанавливаем конец диапазона равным последнему индексу списка
    if end is None:
        end = len(arr) - 1
    # Базовый случай 1: диапазон пуст (элемент не найден)
    if start > end:
        return -1
    mid = (start + end) // 2
    if arr[mid] == target:
        return mid 
    elif target < arr[mid]:
        return binary_search(arr, target, start, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, end)
    
sorted_list = [1, 3, 5, 7, 9, 11, 13]

# Поиск существующего элемента
index = binary_search(sorted_list, 7)
print(f"Индекс числа 7: {index}")

# Поиск несуществующего элемента
index_not_found = binary_search(sorted_list, 8)
print(f"Индекс числа 8: {index_not_found}") 

def defbinary_search_recursive(arr, low, high, target):
    if low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            return defbinary_search_recursive(arr, mid + 1, high, target)
        else:
            return defbinary_search_recursive(arr, low, mid - 1, target)
    else:
        return -1 # Если элемент не найден

arr = [10, 20, 30, 40, 50]
target = 30
print("=" * 20)
print("Второй вариант")
print("Индекс элемента:", defbinary_search_recursive(arr, 0, len(arr) - 1, target))