import sys
from crud import (
    create_category, get_all_categories, get_category_by_id,
    create_supplier, get_all_suppliers, deactivate_supplier,
    create_product, get_all_products, get_product_by_id, update_product_prices,
    deactivate_product, create_stock_movement, get_product_by_category, 
    get_product_by_supplier, get_movements_by_product, delete_category,
    delete_supplier, delete_product, delete_stock_movement
)
from reports import (
    get_products_with_category_and_supplier, get_movements_with_product,
    get_products_count_by_category, get_products_count_by_supplier,
    get_current_stock_by_product, get_low_stock_products,
    get_total_purchase_value, get_total_selling_value, get_potential_profit
)
from decimal import Decimal

def print_menu():
    print("\n" + "="*50)
    print("Inventory Manager CLI")
    print("="*50)
    print("1. Создать категорию")
    print("2. Показать все категории")
    print("3. Создать поставщика")
    print("4. Показать всех поставщиков")
    print("5. Деактивировать поставщика")
    print("6. Создать товар")
    print("7. Показать все товары")
    print("8. Показать товар по ID")
    print("9. Обновить цену товара")
    print("10. Деактивировать товар")
    print("11. Добавить поступление товара (IN)")
    print("12. Добавить списание товара (OUT)")
    print("13. Добавить корректировку остатка (ADJUST)")
    print("14. Показать историю операций")
    print("15. Показать операции по товару")
    print("16. Показать текущие остатки")
    print("17. Показать товары, которые заканчиваются")
    print("18. Показать общую стоимость склада")
    print("19. Показать товары по категориям")
    print("20. Показать товары по поставщикам")
    print("0. Выход")
    print("-"*50)

def main():
    while True:
        print_menu()
        choice = input("Выберите действие (0–20): ").strip()

        try:
            if choice == "1":
                name = input("Название категории: ").strip()
                if name:
                    category = create_category(name)
                    print(f"Категория '{category.name}' создана с ID: {category.id}")
                else:
                    print("Название категории не может быть пустым!")

            elif choice == "2":
                categories = get_all_categories()
                print("\nКатегории:")
                for cat in categories:
                    print(f"{cat.id}. {cat.name}")

            elif choice == "3":
                name = input("Название поставщика: ").strip()
                phone = input("Телефон (опционально): ").strip() or None
                email = input("Email (опционально): ").strip() or None
                if name:
                    supplier = create_supplier(name, phone, email)
                    print(f"Поставщик '{supplier.name}' создан с ID: {supplier.id}")
                else:
                    print("Название поставщика не может быть пустым!")

            elif choice == "4":
                suppliers = get_all_suppliers()
                print("\nПоставщики: ")
                for sup in suppliers:
                    print(f"{sup.id}. {sup.name}")

            elif choice == "5":
                try:
                    supplier_id = int(input("ID поставщика для деактивации: "))
                    if deactivate_supplier(supplier_id):
                        print(f"Поставщик с ID {supplier_id} деактивирован")
                    else:
                        print(f"Поставщик с ID {supplier_id} не найден")
                except ValueError:
                    print("Введите корректный ID (число)")

            elif choice == "6":
                name = input("Название товара: ").strip()
                sku = input("SKU товара: ").strip()
                try:
                    category_id = int(input("ID категории: "))
                    supplier_id_input = input("ID поставщика (опционально, оставьте пустым если нет): ").strip()
                    supplier_id = int(supplier_id_input) if supplier_id_input else None
                    purchase_price = Decimal(input("Закупочная цена: "))
                    selling_price = Decimal(input("Продажная цена: "))
                    min_quantity = int(input("Минимальный остаток: "))

                    product = create_product(
                        name, sku, category_id, supplier_id,purchase_price, selling_price, min_quantity
                    )
                    print(f"Товар '{product.name}' создан с ID: {product.id}")
                except (ValueError, Decimal.InvalidOperation) as e:
                    print(f"Ошибка ввода данных: {e}")

             

            elif choice == "0":
                print("Выход из программы.")
                break
            else:
                print("Неверный выбор. Попробуйте снова.")
        except ValueError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")

main()