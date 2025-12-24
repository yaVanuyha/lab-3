# Абстрактный класс с шаблонным методом
class OrderProcessing:
    def process_order(self):
        """Шаблонный метод - общий процесс оформления"""
        self.select_items()
        self.fill_details()
        self.pay()
        self.deliver()
        print("Заказ оформлен!\n")
    
    def select_items(self):
        """Выбор товаров - одинаков для всех"""
        print("1. Выбираем товары в корзину")
    
    def fill_details(self):
        """Оформление - одинаково для всех"""
        print("2. Заполняем данные покупателя")
    
    def pay(self):
        """Оплата - шаг, который нужно реализовать"""
        pass
    
    def deliver(self):
        """Доставка - шаг, который нужно реализовать"""
        pass


# Обычная обработка заказа
class StandardOrder(OrderProcessing):
    def pay(self):
        print("3. Оплата: карта/наличные при получении")
    
    def deliver(self):
        print("4. Доставка: курьером (3-5 дней)")


# Экспресс обработка заказа
class ExpressOrder(OrderProcessing):
    def pay(self):
        print("3. Оплата: только онлайн (для ускорения)")
    
    def deliver(self):
        print("4. Доставка: срочная (завтра)")


# Класс заказа
class Order:
    def __init__(self, customer, items):
        self.customer = customer
        self.items = items
        self.processing = None
    
    def set_processing(self, processing_type):
        """Выбираем тип обработки"""
        self.processing = processing_type
    
    def make_order(self):
        """Оформляем заказ"""
        print(f"\n=== Заказ для {self.customer} ===")
        if self.processing:
            self.processing.process_order()
        else:
            print("Ошибка: не выбран тип заказа")


# Главная программа
def main():
    print("=== Система оформления заказов ===\n")
    
    # Создаем заказ
    order1 = Order("Иван Иванов", ["Ноутбук", "Мышь"])
    
    # Обычный заказ
    print("1. Обычный заказ:")
    order1.set_processing(StandardOrder())
    order1.make_order()
    
    # Экспресс заказ
    print("2. Экспресс заказ:")
    order1.set_processing(ExpressOrder())
    order1.make_order()
    
    # Еще один заказ
    print("3. Еще один заказ:")
    order2 = Order("Петр Петров", ["Книга", "Ручка"])
    order2.set_processing(ExpressOrder())
    order2.make_order()

"""
Вопрос: Как добавить новый тип заказа (например, с предоплатой)?

Ответ: Просто создать новый класс

"""

if __name__ == "__main__":
    main()