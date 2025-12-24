# Наблюдатели (те, кто получают уведомления)
class Client:
    def notify(self, order_num, status):
        print(f"Клиент: Заказ {order_num} - {status}")


class Manager:
    def notify(self, order_num, status):
        print(f"Менеджер: Заказ {order_num} - {status}")


class Analytics:
    def notify(self, order_num, status):
        print(f"Аналитика: заказ {order_num} - {status}")


# Заказ (тот, за кем наблюдают)
class Order:
    def __init__(self, number):
        self.number = number
        self.status = "Оформлен"
        self.subscribers = []  # список тех, кто подписан
    
    def subscribe(self, subscriber):
        """Добавить подписчика"""
        if subscriber not in self.subscribers:
            self.subscribers.append(subscriber)
    
    def unsubscribe(self, subscriber):
        """Убрать подписчика"""
        if subscriber in self.subscribers:
            self.subscribers.remove(subscriber)
    
    def change_status(self, new_status):
        """Изменить статус и оповестить всех"""
        print(f"\nЗаказ {self.number}: {self.status} -> {new_status}")
        self.status = new_status
        
        # Оповещаем всех подписчиков
        for sub in self.subscribers:
            sub.notify(self.number, self.status)


# Главная программа
def main():
    print("=== Уведомления о заказах ===")
    
    # Создаем заказ
    order1 = Order("001")
    
    # Создаем тех, кто хочет следить за заказом
    client1 = Client()
    manager1 = Manager()
    analytics1 = Analytics()
    
    # Подписываем их на заказ
    order1.subscribe(client1)
    order1.subscribe(manager1)
    order1.subscribe(analytics1)
    
    # Меняем статусы (все получат уведомления)
    order1.change_status("В обработке")
    order1.change_status("Отправлен")
    order1.change_status("Доставлен")
    
    # Отписываем аналитику
    order1.unsubscribe(analytics1)
    
    # Добавляем новый статус (аналитика уже не получит)
    print("\n--- Новый статус ---")
    order1.change_status("Проверен")


"""
Вопрос про безопасность:

Нужны ли доп.классы для безопасности?
Наверное да, потому что:
1. Не все должны видеть все уведомления
2. Нужно проверять, кто имеет право подписываться
3. Может быть нужно шифрование данных
"""

if __name__ == "__main__":
    main()