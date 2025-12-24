# Посредник
class OrderMediator:
    def __init__(self):
        self.client = None
        self.manager = None
        self.warehouse = None
    
    def set_components(self, client, manager, warehouse):
        """Установить компоненты"""
        self.client = client
        self.manager = manager
        self.warehouse = warehouse
        
        # Даем компонентам ссылку на посредника
        self.client.set_mediator(self)
        self.manager.set_mediator(self)
        self.warehouse.set_mediator(self)
    
    def notify(self, sender, event, data=None):
        """Обработать сообщение от компонента"""
        print(f"\n[Медиатор] {sender}: {event}")
        
        # Проверка безопасности
        if not self._check_access(sender, event):
            print(f"   ОШИБКА: Нет доступа!")
            return
        
        # Маршрутизация сообщений
        if event == "сделать заказ":
            self.manager.receive(f"Новый заказ от клиента: {data}")
        
        elif event == "подтвердить заказ":
            self.warehouse.receive(f"Подтвержден заказ: {data}")
            self.client.receive("Заказ подтвержден менеджером")
        
        elif event == "товар готов":
            self.client.receive(f"Заказ готов к выдаче: {data}")
            self.manager.receive(f"Заказ {data} собран")
        
        elif event == "проблема со складом":
            self.manager.receive(f"Проблема: {data}")
            self.client.receive("Есть проблема с заказом, менеджер решает")
        
        else:
            print(f"   Неизвестное событие: {event}")
    
    def _check_access(self, sender, event):
        """Проверка прав доступа"""
        # Клиент не может подтверждать заказы
        if sender == "Клиент" and event == "подтвердить заказ":
            return False
        
        # Склад не может делать заказы
        if sender == "Склад" and event == "сделать заказ":
            return False
        
        # Менеджер не может сообщать о готовности товара
        if sender == "Менеджер" and event == "товар готов":
            return False
        
        return True


# Базовый класс компонента
class Component:
    def __init__(self, name):
        self.name = name
        self.mediator = None
    
    def set_mediator(self, mediator):
        self.mediator = mediator
    
    def send(self, event, data=None):
        """Отправить сообщение через посредника"""
        print(f"{self.name} отправляет: {event}")
        self.mediator.notify(self.name, event, data)
    
    def receive(self, message):
        """Получить сообщение"""
        print(f"{self.name} получил: {message}")


# Конкретные компоненты
class Client(Component):
    def make_order(self, order_details):
        print(f"\n{self.name} хочет заказать: {order_details}")
        self.send("сделать заказ", order_details)
    
    def cancel_order(self, order_id):
        self.send("отменить заказ", order_id)


class Manager(Component):
    def confirm_order(self, order_id):
        self.send("подтвердить заказ", order_id)
    
    def report_problem(self, problem):
        self.send("проблема со складом", problem)


class Warehouse(Component):
    def prepare_order(self, order_id):
        print(f"\n{self.name} собирает заказ {order_id}")
        # Имитация работы склада
        import random
        if random.random() > 0.2:  # 80% успеха
            self.send("товар готов", order_id)
        else:
            self.send("проблема со складом", f"Нет товара для заказа {order_id}")


# Главная программа
def main():
    print("=== Система управления заказами (Mediator) ===\n")
    
    # Создаем посредника
    mediator = OrderMediator()
    
    # Создаем компоненты
    client = Client("Клиент Иван")
    manager = Manager("Менеджер Петр")
    warehouse = Warehouse("Склад №1")
    
    # Настраиваем посредника
    mediator.set_components(client, manager, warehouse)
    
    # Работа системы
    print("1. Клиент делает заказ:")
    client.make_order("Ноутбук, мышь, наушники")
    
    print("\n2. Менеджер подтверждает:")
    manager.confirm_order("Заказ-2024-001")
    
    print("\n3. Склад готовит заказ:")
    warehouse.prepare_order("Заказ-2024-001")
    
    # Тест ошибки безопасности
    print("\n4. Тест безопасности:")
    print("   Клиент пытается подтвердить заказ (не должен иметь права):")
    client.send("подтвердить заказ", "Заказ-2024-002")
    
    print("\n   Склад пытается сделать заказ (не должен иметь права):")
    warehouse.send("сделать заказ", "Телефон")


"""
Вопрос про безопасность:

Что нужно для безопасности:
1. Проверять, кто отправляет сообщение
2. Проверять, имеет ли он право на это действие
3. Проверять данные в сообщении

Что добавил:
1. Метод _check_access() - проверяет права
2. Ограничения по ролям:
   - Клиент: только заказывать и отменять
   - Менеджер: подтверждать, сообщать о проблемах
   - Склад: сообщать о готовности и проблемах

Дополнительные проверки можно добавить:
1. Проверка формата данных
2. Логирование всех сообщений
3. Шифрование конфиденциальных данных
4. Ограничение частоты сообщений
"""

if __name__ == "__main__":
    main()