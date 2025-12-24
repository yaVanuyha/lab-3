# Состояния заказа
class OrderState:
    def process(self):
        pass
    
    def status(self):
        pass


class NewState(OrderState):
    def process(self):
        print("Новый -> В обработке")
        return ProcessingState()
    
    def status(self):
        return "Новый"


class ProcessingState(OrderState):
    def process(self):
        print("В обработке -> Отправлен")
        return SentState()
    
    def status(self):
        return "В обработке"


class SentState(OrderState):
    def process(self):
        print("Отправлен -> Доставлен")
        return DeliveredState()
    
    def status(self):
        return "Отправлен"


class DeliveredState(OrderState):
    def process(self):
        print("Уже доставлен, дальше нельзя")
        return self
    
    def status(self):
        return "Доставлен"


class CancelledState(OrderState):
    def process(self):
        print("Отменен, ничего нельзя сделать")
        return self
    
    def status(self):
        return "Отменен"


# Заказ
class Order:
    def __init__(self, number):
        self.number = number
        self.state = NewState()
    
    def process(self):
        """Обработать заказ (перейти к следующему состоянию)"""
        print(f"\nЗаказ {self.number}: {self.state.status()}")
        
        # Получаем новое состояние
        new_state = self.state.process()
        
        # Проверяем, можно ли перейти
        if self._can_change():
            self.state = new_state
        else:
            print("Переход невозможен!")
    
    def cancel(self):
        """Отменить заказ"""
        print(f"\nЗаказ {self.number}: отмена")
        
        # Можно отменить только новый или в обработке
        if isinstance(self.state, (NewState, ProcessingState)):
            self.state = CancelledState()
            print("Заказ отменен")
        else:
            print(f"Нельзя отменить в статусе: {self.state.status()}")
    
    def _can_change(self):
        """Проверка возможности изменения"""
        # Нельзя менять доставленные и отмененные
        if isinstance(self.state, (DeliveredState, CancelledState)):
            return False
        return True
    
    def show(self):
        """Показать текущий статус"""
        print(f"Заказ {self.number}: {self.state.status()}")


# Главная программа
def main():
    print("=== Управление состояниями заказа ===\n")
    
    # Создаем заказ
    order = Order("001")
    
    # Проходим все состояния
    order.process()  # Новый -> В обработке
    order.process()  # В обработке -> Отправлен
    order.process()  # Отправлен -> Доставлен
    
    # Пробуем еще раз (не должно работать)
    order.process()
    
    # Новый заказ с отменой
    print("\n=== Второй заказ ===")
    order2 = Order("002")
    order2.process()  # Новый -> В обработке
    order2.cancel()   # Отменяем
    order2.process()  # Не должно работать


"""
Вопрос: Как обеспечить правильные переходы?

Ответ:
1. Добавить проверку _can_change() 
2. В конечных состояниях (Доставлен, Отменен) запретить переходы
3. В методе cancel() проверить, можно ли отменять из текущего состояния

Дополнительные методы можно добавить:
- set_state() - установить состояние вручную (для админа)
- get_history() - история изменений состояния
- available_actions() - что можно сделать сейчас
"""

if __name__ == "__main__":
    main()