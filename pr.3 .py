catalog = {
    1: {"name": "Навушники", "price": 1250.0, "stock": 6},
    2: {"name": "Клавіатура", "price": 890.5, "stock": 4},
    3: {"name": "Мишка", "price": 450.0, "stock": 10},
    4: {"name": "Вебкамера", "price": 1520.0, "stock": 3},
}

cart = {}  # {id_товару: кількість_у_кошику}
ADMIN_LOGIN = "admin"
ADMIN_PASS = "1234"

# Лямбда-функції для форматування ціни та підрахунку вартості позиції
format_price = lambda amount: f"{amount:.2f}грн"
item_total = lambda price, qty: price * qty


def show_catalog() -> None:
    print("\n--- Каталог товарів ---")
    for item_id, info in catalog.items():
        print(
            f"{item_id}. {info['name']} | "
            f"Ціна: {format_price(info['price'])} | "
            f"В наявності: {info['stock']} шт."
        )


def add_to_cart() -> None:
    show_catalog()
    try:
        item_id = int(input("Введіть ID товару для додавання: "))
        qty = int(input("Введіть кількість: "))
    except ValueError:
        print("Помилка: потрібно вводити цілі числа.")
        return

    if item_id not in catalog:
        print("Такого товару немає в каталозі.")
        return

    if qty <= 0:
        print("Кількість має бути більшою за 0.")
        return

    in_cart = cart.get(item_id, 0)
    available = catalog[item_id]["stock"]

    if in_cart + qty > available:
        print(f"Недостатньо товару на складі. Доступно ще: {available - in_cart} шт.")
        return

    cart[item_id] = in_cart + qty
    print(f"Додано '{catalog[item_id]['name']}' ({qty} шт.) у кошик.")


def remove_from_cart() -> None:
    if not cart:
        print("\nКошик порожній.")
        return

    show_cart()
    try:
        item_id = int(input("Введіть ID товару для видалення: "))
    except ValueError:
        print("Помилка: введіть числовий ID.")
        return

    if item_id not in cart:
        print("Цього товару немає в кошику.")
        return

    removed_name = catalog[item_id]["name"]
    del cart[item_id]
    print(f"Товар '{removed_name}' видалено з кошика.")


def show_cart() -> float:
    if not cart:
        print("\nКошик порожній.")
        return 0.0

    print("\n--- Ваш кошик ---")
    total_sum = 0.0
    for item_id, qty in cart.items():
        info = catalog[item_id]
        line_sum = item_total(info["price"], qty)
        total_sum += line_sum
        print(
            f"{item_id}. {info['name']} — {qty} шт. × {format_price(info['price'])} "
            f"= {format_price(line_sum)}"
        )
    print(f"Разом до сплати: {format_price(total_sum)}")
    return total_sum


def checkout() -> None:
    if not cart:
        print("\nКошик порожній, нічого купувати.")
        return

    total_sum = show_cart()
    confirm = input("Підтвердити покупку? (так/ні): ").strip().lower()
    if confirm != "так":
        print("Покупку скасовано.")
        return

    # Перевіряємо та списуємо залишки зі складу
    for item_id, qty in cart.items():
        if qty > catalog[item_id]["stock"]:
            print(f"Не вистачає залишку для '{catalog[item_id]['name']}'. Покупку скасовано.")
            return

    for item_id, qty in cart.items():
        catalog[item_id]["stock"] -= qty

    print(f"Дякуємо за покупку! Сплачено: {format_price(total_sum)}.")
    cart.clear()


def admin_panel() -> None:
    login = input("Логін адміністратора: ").strip()
    password = input("Пароль адміністратора: ").strip()

    if login != ADMIN_LOGIN or password != ADMIN_PASS:
        print("Невірний логін або пароль адміністратора.")
        return

    print("\n--- Залишки товарів (Адміністратор) ---")
    # Використовуємо lambda з sorted(), щоб вивести товари за зростанням залишку
    sorted_items = sorted(catalog.items(), key=lambda pair: pair[1]["stock"])
    for item_id, info in sorted_items:
        print(
            f"ID {item_id} | {info['name']} | "
            f"Залишок: {info['stock']} шт. | "
            f"Ціна: {format_price(info['price'])}"
        )
        
       
def main() -> None:
    while True:
        print("\n=== МІНІ-МАГАЗИН ===")
        print("1. Переглянути каталог")
        print("2. Додати товар у кошик")
        print("3. Видалити товар із кошика")
        print("4. Переглянути кошик")
        print("5. Купити товари з кошика")
        print("6. Вхід як адміністратор (залишки)")
        print("0. Вихід")

        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            show_catalog()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            remove_from_cart()
        elif choice == "4":
            show_cart()
        elif choice == "5":
            checkout()
        elif choice == "6":
            admin_panel()
        elif choice == "0":
            print("До зустрічі!")
            break
        else:
            print("Невірний пункт меню, спробуйте ще раз.")


if name == "main":
    main()