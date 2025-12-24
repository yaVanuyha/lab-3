# Товары (из прошлой лабы)
class Product:
    def __init__(self, name, price, weight):
        self.name = name
        self.price = price
        self.weight = weight
    
    def accept(self, visitor):
        """Принять посетителя"""
        return visitor.visit_product(self)


class Box:
    def __init__(self, name):
        self.name = name
        self.items = []
    
    def add(self, item):
        self.items.append(item)
    
    def accept(self, visitor):
        """Принять посетителя"""
        return visitor.visit_box(self)


# Посетитель (Visitor)
class Visitor:
    def visit_product(self, product):
        pass
    
    def visit_box(self, box):
        pass


# Калькулятор доставки
class DeliveryCalculator(Visitor):
    def visit_product(self, product):
        # Доставка: 100 руб за кг
        cost = product.weight * 100
        print(f"Доставка {product.name}: {cost} руб.")
        return cost
    
    def visit_box(self, box):
        # Доставка коробки = сумма доставки всех товаров внутри
        total = 0
        for item in box.items:
            total += item.accept(self)  # Рекурсивный расчет
        print(f"Доставка коробки '{box.name}': {total} руб.")
        return total


# Калькулятор налогов
class TaxCalculator(Visitor):
    def visit_product(self, product):
        # Налог: 20% от цены
        tax = product.price * 0.2
        print(f"Налог {product.name}: {tax} руб.")
        return tax
    
    def visit_box(self, box):
        # Налог коробки = сумма налогов всех товаров
        total = 0
        for item in box.items:
            total += item.accept(self)
        print(f"Налог коробки '{box.name}': {total} руб.")
        return total


# Главная программа
def main():
    print("=== Расчет стоимости доставки и налогов ===\n")
    
    # Создаем товары
    laptop = Product("Ноутбук", 50000, 2)
    mouse = Product("Мышь", 1500, 0.1)
    book = Product("Книга", 500, 0.3)
    
    # Создаем коробку
    box = Box("Техника")
    box.add(laptop)
    box.add(mouse)
    
    # Создаем посетителей
    delivery_calc = DeliveryCalculator()
    tax_calc = TaxCalculator()
    
    # Расчет для отдельных товаров
    print("1. Расчет для отдельных товаров:")
    laptop.accept(delivery_calc)
    mouse.accept(delivery_calc)
    book.accept(delivery_calc)
    
    print("\n2. Расчет налогов для товаров:")
    laptop.accept(tax_calc)
    mouse.accept(tax_calc)
    book.accept(tax_calc)
    
    # Расчет для коробки
    print("\n3. Расчет для коробки:")
    print("Доставка:")
    total_delivery = box.accept(delivery_calc)
    
    print("\nНалоги:")
    total_tax = box.accept(tax_calc)
    
    # Итог
    print(f"\nИтого для коробки:")
    print(f"  Доставка: {total_delivery} руб.")
    print(f"  Налоги: {total_tax} руб.")


"""
Вопрос: Как добавить новый расчет (например, скидки)?

Ответ: Просто создать новый класс-посетитель

Шаг 1: Создаем нового посетителя
"""
class DiscountCalculator(Visitor):
    def visit_product(self, product):
        # Скидка 10% на товары дороже 10000
        discount = product.price * 0.1 if product.price > 10000 else 0
        print(f"Скидка на {product.name}: {discount} руб.")
        return discount
    
    def visit_box(self, box):
        # Скидка на коробку = сумма скидок товаров
        total = 0
        for item in box.items:
            total += item.accept(self)
        print(f"Общая скидка на коробку: {total} руб.")
        return total

"""
Шаг 2: Используем его
"""
def test_discount():
    print("\n=== Тест нового расчета (скидки) ===")
    
    laptop = Product("Ноутбук", 50000, 2)
    mouse = Product("Мышь", 1500, 0.1)
    
    box = Box("Техника")
    box.add(laptop)
    box.add(mouse)
    
    discount_calc = DiscountCalculator()
    box.accept(discount_calc)

"""
Изменения в коде:
1. Только добавили новый класс DiscountCalculator
2. Существующий код не трогали

Преимущества:
- Легко добавлять новые расчеты
- Не нужно менять классы товаров
- Каждый расчет в отдельном классе
"""

if __name__ == "__main__":
    main()
    test_discount()