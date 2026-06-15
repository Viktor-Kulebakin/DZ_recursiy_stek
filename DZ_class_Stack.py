class Stack:
    def __init__(self):
        self._items = []  

    def push(self, item):        
        self._items.append(item)

    def pop(self):       
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):        
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):       
        return len(self._items) == 0

    def __str__(self):       
        return f"Stack({self._items})"

stack = Stack()
# Проверяем, что стек пуст
print(f"Пуст ли стек? {stack.is_empty()}") 

# Добавляем элементы (push)
stack.push(10)
stack.push(20)
stack.push(30)
print(f"Содержимое стека: {stack}")

print("--- Безопасное опустошение стека ---")
while True:
    try:
        item = stack.pop()
        print(f"Успешно извлечено: {item}")
    except IndexError as e:        
        print(f"Ошибка: {e}. Стек пуст.")
        break
try:
    stack.pop()
except IndexError as e:
    print(f"Обработанная ошибка при повторном вызове pop: {e}")