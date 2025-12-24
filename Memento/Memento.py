import copy


# Корзина покупок
class ShoppingCart:
    def __init__(self):
        self.items = []
    
    def add_item(self, item):
        self.items.append(item)
        print(f"Добавлено: {item}")
    
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"Удалено: {item}")
        else:
            print(f"Товар {item} не найден")
    
    def show(self):
        if self.items:
            print(f"Корзина: {', '.join(self.items)}")
        else:
            print("Корзина пуста")
    
    def save(self):
        """Сохранить текущее состояние"""
        return CartMemento(copy.deepcopy(self.items))
    
    def restore(self, memento):
        """Восстановить состояние"""
        self.items = copy.deepcopy(memento.items)
        print("Состояние восстановлено")


# Сохраненное состояние (мементо)
class CartMemento:
    def __init__(self, items):
        self.items = items


# Управление сохранениями
class Caretaker:
    def __init__(self, cart):
        self.cart = cart
        self.history = []  # история сохранений
        self.current = -1  # текущая позиция в истории
    
    def save(self):
        """Сохранить текущее состояние"""
        # Удаляем все сохранения после текущей позиции
        if self.current < len(self.history) - 1:
            self.history = self.history[:self.current + 1]
        
        memento = self.cart.save()
        self.history.append(memento)
        self.current = len(self.history) - 1
        print(f"Сохранено. Всего сохранений: {len(self.history)}")
    
    def undo(self):
        """Отменить последнее действие"""
        if self.current > 0:
            self.current -= 1
            self.cart.restore(self.history[self.current])
        else:
            print("Нечего отменять")
    
    def redo(self):
        """Вернуть отмененное действие"""
        if self.current < len(self.history) - 1:
            self.current += 1
            self.cart.restore(self.history[self.current])
        else:
            print("Нечего возвращать")
    
    def show_history(self):
        """Показать историю"""
        print(f"\nИстория (текущая позиция: {self.current}):")
        for i, memento in enumerate(self.history):
            mark = ">" if i == self.current else " "
            print(f"{mark} {i}: {memento.items}")


# Главная программа
def main():
    print("=== Корзина покупок с отменой действий ===\n")
    
    # Создаем корзину
    cart = ShoppingCart()
    caretaker = Caretaker(cart)
    
    # Сохраняем начальное состояние
    caretaker.save()
    
    # Добавляем товары с сохранениями
    print("1. Добавляем товары:")
    cart.add_item("Яблоки")
    caretaker.save()
    
    cart.add_item("Молоко")
    caretaker.save()
    
    cart.add_item("Хлеб")
    caretaker.save()
    
    cart.show()
    
    # Отменяем действия
    print("\n2. Отменяем 2 действия:")
    caretaker.undo()  # Убираем хлеб
    caretaker.undo()  # Убираем молоко
    cart.show()
    
    # Возвращаем отмененное
    print("\n3. Возвращаем отмененное:")
    caretaker.redo()  # Возвращаем молоко
    cart.show()
    
    # Еще изменения
    print("\n4. Новые изменения:")
    cart.add_item("Сыр")
    caretaker.save()
    
    cart.remove_item("Яблоки")
    caretaker.save()
    
    cart.show()
    
    # Показываем историю
    caretaker.show_history()
    
    # Отменяем несколько раз
    print("\n5. Отменяем все до начала:")
    caretaker.undo()
    caretaker.undo()
    caretaker.undo()
    caretaker.undo()  # Больше нечего отменять
    cart.show()


"""
Вопрос: Как хранить несколько точек сохранения?

Ответ: В списке (истории). Каждое сохранение - это отдельный объект Memento в списке.

Вопрос: Какие ограничения?

1. Память: если много сохранений, может закончиться память
2. Не все можно сохранить: сложные объекты могут не копироваться
3. Производительность: копирование больших объектов медленное
4. Безопасность: кто угодно может восстановить любое состояние

Решение ограничений:
1. Ограничить количество сохранений (например, только 10 последних)
2. Использовать сериализацию вместо deepcopy
3. Добавить проверки перед восстановлением
"""

if __name__ == "__main__":
    main()