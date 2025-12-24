# Обработчик запросов
class Handler:
    def __init__(self):
        self.next_handler = None
    
    def set_next(self, handler):
        self.next_handler = handler
        return handler
    
    def handle(self, request, amount):
        if self.next_handler:
            return self.next_handler.handle(request, amount)
        else:
            print(f"Запрос '{request}' никто не обработал")
            return None


# Менеджер (обрабатывает до 1000 руб)
class ManagerHandler(Handler):
    def handle(self, request, amount):
        if amount <= 1000:
            print(f"Менеджер обработал возврат: {request} ({amount} руб.)")
            return f"Одобрено менеджером"
        else:
            print(f"Менеджер: сумма {amount} слишком большая, передаю дальше")
            return super().handle(request, amount)


# Руководитель (обрабатывает до 5000 руб)
class SupervisorHandler(Handler):
    def handle(self, request, amount):
        if amount <= 5000:
            print(f"Руководитель обработал возврат: {request} ({amount} руб.)")
            return f"Одобрено руководителем"
        else:
            print(f"Руководитель: сумма {amount} слишком большая, передаю дальше")
            return super().handle(request, amount)


# Служба поддержки (обрабатывает все остальное)
class SupportHandler(Handler):
    def handle(self, request, amount):
        print(f"Служба поддержки обработала возврат: {request} ({amount} руб.)")
        return f"Одобрено службой поддержки"


# Главная программа
def main():
    print("=== Система обработки возвратов ===\n")
    
    # Создаем обработчиков
    manager = ManagerHandler()
    supervisor = SupervisorHandler()
    support = SupportHandler()
    
    # Настраиваем цепочку: менеджер -> руководитель -> поддержка
    manager.set_next(supervisor).set_next(support)
    
    # Тестовые запросы
    requests = [
        ("Сломанная мышка", 800),
        ("Не понравился товар", 3000),
        ("Дорогой ноутбук", 45000),
        ("Не подошел размер", 500),
    ]
    
    # Обрабатываем все запросы
    for req, amount in requests:
        print(f"\nЗапрос: {req}, сумма: {amount} руб.")
        result = manager.handle(req, amount)
        if result:
            print(f"Результат: {result}")


"""
Вопрос: Что делать, если никто не обработал запрос?

Решение:
1. В базовом классе Handler добавить обработку конца цепочки
2. Возвращать сообщение "Запрос не обработан"
3. Можно добавить финального обработчика, который ловит все

Изменения в системе:
1. В методе handle() базового класса добавить проверку на конец цепочки
2. Возвращать значение по умолчанию
3. Можно добавить логирование необработанных запросов

Пример улучшения:
"""

class FinalHandler(Handler):
    def handle(self, request, amount):
        print(f"Финальный обработчик: запрос '{request}' не подошел ни под одно условие")
        return "Отказано: ни один обработчик не смог обработать"

# Тест с финальным обработчиком
def test_with_final():
    print("\n=== Тест с финальным обработчиком ===")
    
    manager = ManagerHandler()
    supervisor = SupervisorHandler()
    support = SupportHandler()
    final = FinalHandler()
    
    # Цепочка с финальным обработчиком
    manager.set_next(supervisor).set_next(support).set_next(final)
    
    # Запрос, который никто не обработает
    print("\nСпециальный запрос:")
    result = manager.handle("Неизвестная причина", -100)
    print(f"Результат: {result}")


if __name__ == "__main__":
    main()
    test_with_final()