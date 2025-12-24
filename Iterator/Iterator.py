# Товар
class Product:
    def __init__(self, name, category, price, rating):
        self.name = name
        self.category = category
        self.price = price
        self.rating = rating  # популярность 1-5


# Итератор (общий интерфейс)
class CatalogIterator:
    def has_next(self):
        pass
    
    def next(self):
        pass
    
    def reset(self):
        pass


# Итератор по категориям
class CategoryIterator(CatalogIterator):
    def __init__(self, products, category=None):
        self.products = products
        self.category = category
        self.index = 0
    
    def has_next(self):
        # Проверяем, есть ли еще товары нужной категории
        for i in range(self.index, len(self.products)):
            if self.category is None or self.products[i].category == self.category:
                return True
        return False
    
    def next(self):
        # Ищем следующий товар нужной категории
        while self.index < len(self.products):
            product = self.products[self.index]
            self.index += 1
            if self.category is None or product.category == self.category:
                return product
        return None
    
    def reset(self):
        self.index = 0


# Итератор по цене (от дешевых)
class PriceIterator(CatalogIterator):
    def __init__(self, products):
        # Сортируем товары по цене
        self.products = sorted(products, key=lambda p: p.price)
        self.index = 0
    
    def has_next(self):
        return self.index < len(self.products)
    
    def next(self):
        if self.has_next():
            product = self.products[self.index]
            self.index += 1
            return product
        return None
    
    def reset(self):
        self.index = 0


# Итератор по популярности
class PopularityIterator(CatalogIterator):
    def __init__(self, products):
        # Сортируем по рейтингу (сначала популярные)
        self.products = sorted(products, key=lambda p: p.rating, reverse=True)
        self.index = 0
    
    def has_next(self):
        return self.index < len(self.products)
    
    def next(self):
        if self.has_next():
            product = self.products[self.index]
            self.index += 1
            return product
        return None
    
    def reset(self):
        self.index = 0


# Каталог товаров
class Catalog:
    def __init__(self):
        self.products = []
    
    def add_product(self, product):
        self.products.append(product)
    
    def get_iterator(self, iterator_type, category=None):
        if iterator_type == "category":
            return CategoryIterator(self.products, category)
        elif iterator_type == "price":
            return PriceIterator(self.products)
        elif iterator_type == "popularity":
            return PopularityIterator(self.products)
        return None
    
    def show_products(self, iterator_type, category=None, count=5):
        print(f"\n=== Показ товаров: {iterator_type} ===")
        if category:
            print(f"Категория: {category}")
        
        iterator = self.get_iterator(iterator_type, category)
        
        if not iterator:
            print("Ошибка: неверный тип итератора")
            return
        
        shown = 0
        while iterator.has_next() and shown < count:
            product = iterator.next()
            if product:
                print(f"- {product.name} ({product.category}): {product.price} руб. ★{product.rating}")
                shown += 1
        
        if shown == 0:
            print("Товаров не найдено")


# Главная программа
def main():
    print("=== Каталог магазина (Iterator) ===\n")
    
    # Создаем каталог
    catalog = Catalog()
    
    # Добавляем товары
    catalog.add_product(Product("Ноутбук", "Электроника", 50000, 5))
    catalog.add_product(Product("Мышь", "Электроника", 1500, 4))
    catalog.add_product(Product("Стул", "Мебель", 3000, 3))
    catalog.add_product(Product("Книга", "Книги", 500, 5))
    catalog.add_product(Product("Кружка", "Посуда", 300, 2))
    catalog.add_product(Product("Наушники", "Электроника", 4000, 4))
    catalog.add_product(Product("Стол", "Мебель", 8000, 3))
    catalog.add_product(Product("Ручка", "Канцтовары", 50, 1))
    
    # Показываем разными способами
    catalog.show_products("category", "Электроника")
    catalog.show_products("price")
    catalog.show_products("popularity")
    
    # Пытаемся показать несуществующую категорию
    print("\n=== Проверка: несуществующая категория ===")
    catalog.show_products("category", "Одежда")


"""
Вопрос: Что делать, если нет товаров по критерию?

Решение:
1. Проверять has_next() перед показом
2. Если has_next() возвращает False - показывать "Товаров не найдено"
3. Можно добавить проверку в самом начале

"""

# Дополнительный код для обработки пустых результатов
def safe_show(catalog, iterator_type, category=None):
    iterator = catalog.get_iterator(iterator_type, category)
    
    if not iterator:
        return "Ошибка"
    
    if not iterator.has_next():
        return "Товаров не найдено"
    
    # Показываем товары...
    return "OK"


if __name__ == "__main__":
    main()