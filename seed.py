from crud import create_category, create_supplier, create_product, create_stock_movement
from decimal import Decimal

def seed_database():
    electronics = create_category("Electronics")
    furniture = create_category("Furniture")
    office_supplies = create_category("Office Supplies")
    tools = create_category("Tools")

    tech_trade = create_supplier("TechTrade", "123-456", "info@techtrade.com")
    office_market = create_supplier("OfficeMarket", "234-567", "sales@officemarket.com")
    wood_factory = create_supplier("WoodFactory", "345-678", "contact@woodfactory.com")
    global_tools = create_supplier("GlobalTools", "456-789", "support@globaltools.com")

    laptop = create_product(
        "Laptop Lenovo ThinkPad", "LPT-001", electronics.id, tech_trade.id,
        Decimal('70000.00'), Decimal('95000.00'), 2
    )
    mouse = create_product(
        "Wireless Mouse", "WM-002", electronics.id, tech_trade.id,
        Decimal('1500.00'), Decimal('2500.00'), 5
    )
    chair = create_product(
        "Office Chair", "OC-003", furniture.id, wood_factory.id,
        Decimal('8000.00'), Decimal('12000.00'), 3
    )
    paper = create_product(
        "A4 Paper Pack", "PAP-004", office_supplies.id, office_market.id,
        Decimal('500.00'), Decimal('800.00'), 10
    )
    screwdriver = create_product(
        "Screwdriver Set", "SS-005", tools.id, global_tools.id,
        Decimal('2000.00'), Decimal('3500.00'), 4
    )

    create_stock_movement(laptop.id, "IN", 10, "Поступление первой партии")
    create_stock_movement(mouse.id, "IN", 30, "Поступление мышек")
    create_stock_movement(chair.id, "IN", 15, "Поступление офисных кресел")
    create_stock_movement(paper.id, "IN", 200, "Поступление бумаги")
    create_stock_movement(screwdriver.id, "IN", 25, "Поступление наборов отвёрток")
    create_stock_movement(laptop.id, "OUT", 2, "Продажа 2 ноутбуков")
    create_stock_movement(mouse.id, "OUT", 5, "Продажа 5 мышек")
    create_stock_movement(paper.id, "OUT", 80, "Продажа 80 пачек бумаги")
    create_stock_movement(chair.id, "ADJUST", 1, "Корректировка остатка — обнаружена 1 дополнительная единица")

    print("Тестовые данные успешно загружены в базу!")