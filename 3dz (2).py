class Product:
    def __init__(self, name, price, quantity, category="", description=""):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
        self.description = description
        self.available = quantity > 0

    def update_quantity(self, new_quantity):
        self.quantity = new_quantity
        self.available = new_quantity > 0

    def __str__(self):
        status = "✅ В наявності" if self.available else "❌ Немає в наявності"
        return f"{self.name} - {self.price}₴ ({status})"

class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        if not product.available:
            print(f"❌ Товар '{product.name}' недоступний для покупки")
            return False
        
        if quantity > product.quantity:
            print(f"❌ Недостатня кількість товару '{product.name}'. Доступно: {product.quantity}")
            return False

        if product.name in self.items:
            self.items[product.name]['quantity'] += quantity
        else:
            self.items[product.name] = {
                'product': product,
                'quantity': quantity,
                'price': product.price
            }
        
        print(f"✅ Товар '{product.name}' додано до кошика (кількість: {quantity})")
        return True

    def remove_product(self, product_name, quantity=None):
        if product_name not in self.items:
            print(f"❌ Товар '{product_name}' не знайдено в кошику")
            return False

        if quantity is None or quantity >= self.items[product_name]['quantity']:
            del self.items[product_name]
            print(f"✅ Товар '{product_name}' повністю видалено з кошика")
        else:
            self.items[product_name]['quantity'] -= quantity
            print(f"✅ Кількість товару '{product_name}' зменшено на {quantity}")

        return True

    def get_total_price(self):
        total = 0
        for item in self.items.values():
            total += item['price'] * item['quantity']
        return total

    def get_total_items(self):
        total = 0
        for item in self.items.values():
            total += item['quantity']
        return total

    def show_cart(self):
        if not self.items:
            print("🛒 Кошик порожній")
            return

        print("\n" + "="*60)
        print("🛒 ВАШ КОШИК:")
        print("="*60)
        
        for i, (name, item) in enumerate(self.items.items(), 1):
            total_price = item['price'] * item['quantity']
            print(f"{i}. {name} - {item['price']}₴ × {item['quantity']} = {total_price}₴")
        
        print("-"*60)
        print(f"📦 Всього товарів: {self.get_total_items()}")
        print(f"💰 Загальна сума: {self.get_total_price()}₴")
        print("="*60)

    def clear_cart(self):
        self.items.clear()
        print("✅ Кошик очищено")

    def checkout(self):
        if not self.items:
            print("❌ Кошик порожній, неможливо оформити замовлення")
            return False

        total = self.get_total_price()
        print(f"\n💳 ОФОРМЛЕННЯ ЗАМОВЛЕННЯ")
        print("="*40)
        print(f"💰 Загальна сума до сплати: {total}₴")
        print("✅ Замовлення успішно оформлено!")
        print("="*40)
        
        self.clear_cart()
        return True

class Store:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        self.products[product.name] = product

    def show_products(self, category=None):
        print("\n📦 ДОСТУПНІ ТОВАРИ:")
        print("="*50)
        
        filtered_products = self.products.values()
        if category:
            filtered_products = [p for p in filtered_products if p.category == category]
        
        if not filtered_products:
            print("Товари не знайдено")
            return

        for i, product in enumerate(filtered_products, 1):
            print(f"{i}. {product}")

def main():
    store = Store()
    
    product1 = Product("iPhone 15", 39999, 10, "Смартфони", "Новий флагман від Apple")
    product2 = Product("Samsung Galaxy S23", 29999, 5, "Смартфони", "Потужний Android-смартфон")
    product3 = Product("MacBook Air", 45999, 3, "Ноутбуки", "Легкий та потужний ноутбук")
    product4 = Product("Навушники Sony", 4999, 0, "Аксесуари", "Бездротові навушники")
    
    store.add_product(product1)
    store.add_product(product2)
    store.add_product(product3)
    store.add_product(product4)
    
    cart = Cart()
    
    store.show_products()
    
    cart.add_product(product1, 2)
    cart.add_product(product2, 1)
    cart.add_product(product4, 1)
    
    cart.show_cart()
    
    cart.remove_product("iPhone 15", 1)
    
    cart.show_cart()
    
    print(f"\n📊 Загальна кількість товарів: {cart.get_total_items()}")
    print(f"💵 Загальна вартість: {cart.get_total_price()}₴")
    
    cart.checkout()
    
    print("\n📋 Товари після покупки:")
    store.show_products()

if __name__ == "__main__":
    main()
