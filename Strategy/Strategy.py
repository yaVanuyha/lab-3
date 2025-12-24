# 1. Абстрактный класс для всех способов оплаты
class PaymentMethod:
    def pay(self, amount):
        pass


# 2. Конкретные способы оплаты
class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплата картой: {amount} руб.")
        return True


class PayPalPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Оплата PayPal: {amount} руб.")
        return True


class CashPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Наличные при получении: {amount} руб.")
        return True


class SberbankPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Сбербанк Онлайн: {amount} руб.")
        return True


# 3. Класс заказа
class Order:
    def __init__(self, number, total):
        self.number = number
        self.total = total
        self.payment = None
    
    def set_payment(self, payment_method):
        self.payment = payment_method
    
    def process(self):
        if self.payment is None:
            print("Не выбран способ оплаты!")
            return False
        
        print(f"\nЗаказ №{self.number}")
        print(f"Сумма: {self.total} руб.")
        return self.payment.pay(self.total)


# 4. Главная программа
def main():
    print("=== Система оплаты магазина ===")
    
    # Создаем заказ
    order = Order("2024-001", 3500)
    
    # Пробуем разные способы оплаты
    print("\n1. Карта:")
    order.set_payment(CardPayment())
    order.process()
    
    print("\n2. PayPal:")
    order.set_payment(PayPalPayment())
    order.process()
    
    print("\n3. Наличные:")
    order.set_payment(CashPayment())
    order.process()
    
    print("\n4. Сбербанк:")
    order.set_payment(SberbankPayment())
    order.process()


if __name__ == "__main__":
    main()