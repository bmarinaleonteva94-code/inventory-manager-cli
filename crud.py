from database import SessionLocal
from models import Category, Supplier, Product, StockMovement
from decimal import Decimal
from sqlalchemy import select, update, delete, func
from typing import Optional, List

def create_category(name: str) -> Optional[Category]:
    with SessionLocal() as session:
        category = Category(name=name)
        session.add(category)
        session.commit()
        session.refresh(category)
        return category

def create_supplier(
    name: str, 
    phone: str, 
    email: str, 
    is_active: bool, 
    created_at
 ) -> Optional[Supplier]:
    with SessionLocal() as session:
        supplier = Supplier(
            name=name,
            phone=phone,
            email=email,
            is_active=is_active,
            created_at=created_at
        )
        session.add(supplier)
        session.commit()
        session.refresh(supplier)
        return supplier
    
def create_product(name: str, sku: str, category_id: int, supplier_id: int, purchase_price: Decimal, selling_price: Decimal, min_quantity: int, is_active: bool, created_at) -> Optional[Product]:
    with SessionLocal() as session:
        product = Product(
            name=name,
            sku=sku,
            category_id=category_id,
            supplier_id=supplier_id,
            purchase_price=purchase_price,
            selling_price=selling_price,
            min_quantity=min_quantity,
            is_active=is_active,
            created_at=created_at
        )
        session.add(product)
        session.commit()
        session.refresh(product)
        return product
    
def create_stock_movement(product_id, movement_type, quantity, comment, created_at):
    with SessionLocal() as session:
        stock_movement = StockMovement(
            product_id=product_id,
            movement_type=movement_type,
            quantity=quantity,
            comment=comment,
            created_at=created_at
        )
        session.add(stock_movement)
        session.commit()
        session.refresh(stock_movement)
        return stock_movement

def get_all_categories() -> List[Category]:
    with SessionLocal() as session:
        stmt = select(Category)
        categories = session.execute(stmt).scalars().all()
        return categories
    

def get_category_by_id(category_id: int) -> Optional[Category]:
    with SessionLocal() as session:
        return session.get(Category, category_id)

def update_category_name(category_id: int, name: str) -> Optional[Category]:
    with SessionLocal() as session:
        category = session.get(Category, category_id)
        if category is None:
            return None
        category.name = name
        session.commit()
        session.refresh(category)
        return category
    
def delete_category(category_id: int) -> bool:
    with SessionLocal() as session:
        category = session.get(Category, category_id)
        if category is None:
            return False
        session.delete(category)
        session.commit()
        return True

def get_all_suppliers():
    with SessionLocal() as session:
        stmt = select(Supplier)
        suppliers = session.execute(stmt).scalars().all()
        return suppliers

def get_supplier_by_id(supplier_id: int):
    with SessionLocal() as session:
        return session.get(Supplier, supplier_id)

def update_supplier_contacts(supplier_id: int, phone: Optional[str] = None, email: Optional[str] = None) -> Optional[Supplier]:
    with SessionLocal() as session:
        supplier = session.get(Supplier, supplier_id)
        if supplier is None:
            return None
        if phone is not None:
            supplier.phone = phone
        if email is not None:
            supplier.email = email
        session.commit()
        session.refresh(supplier)
        return supplier

def deactivate_supplier(supplier_id: int):
    with SessionLocal() as session:
        supplier = session.get(Supplier, supplier_id)
        if supplier is None:
            return None
        supplier.is_active = False
        session.commit()
        session.refresh(supplier)
        return supplier

def delete_supplier(supplier_id: int):
    with SessionLocal() as session:
        supplier = session.get(Supplier, supplier_id)
        if supplier is None:
            return False
        session.delete(supplier)
        session.commit()
        return True

def get_all_products():
    with SessionLocal() as session:
        stmt = select(Product)
        products = session.execute(stmt).scalars().all()
        return products

def get_product_by_id(product_id: int):
    with SessionLocal() as session:
        return session.get(Product, product_id)

def get_product_by_category(category_id: int) -> List[Product]:
    with SessionLocal() as session:
        stmt = select(Product).where(Product.category_id == category_id)
        products = session.execute(stmt).scalars().all()
        return products

def get_product_by_supplier(supplier_id: int) -> List[Product]:
    with SessionLocal() as session:
        stmt = select(Product).where(Product.supplier_id == supplier_id)
        products = session.execute(stmt).scalars().all()
        return products

def update_product_prices(product_id: int, purchase_price: Optional[Decimal] = None, selling_price: Optional[Decimal] = None) -> Optional[Product]:
    with SessionLocal() as session:
        product = session.get(Product, product_id)
        if product is None:
            return None
        if purchase_price is not None:
            product.purchase_price = purchase_price
        if selling_price is not None:
            product.selling_price = selling_price
        session.commit()
        session.refresh(product)
        return product

def update_product_min_quantity(product_id: int, min_quantity: int) -> Optional[Product]:
    with SessionLocal() as session:
        product = session.get(Product, product_id)
        if product is None:
            return None
        product.min_quantity = min_quantity
        session.commit()
        session.refresh(product)
        return product

def deactivate_product(product_id: int):
    with SessionLocal() as session:
        product = session.get(Product, product_id)
        if product is None:
            return None
        product.is_active = False
        session.commit()
        session.refresh(product)
        return product

def delete_product(product_id: int):
    with SessionLocal() as session:
        product = session.get(Product, product_id)
        if product is None:
            return False
        session.delete(product)
        session.commit()
        return True

def get_all_stock_movements():
    with SessionLocal() as session:
        stmt = select(StockMovement)
        stock_movements = session.execute(stmt).scalars().all()
        return stock_movements
    
def get_movements_by_product(product_id: int) -> List[StockMovement]:
    with SessionLocal() as session:
        stmt = select(StockMovement).where(StockMovement.product_id == product_id)
        movements = session.execute(stmt).scalars().all()
        return movements

def delete_stock_movement(stock_movement_id: int):
    with SessionLocal() as session:
        stock_movement = session.get(StockMovement, stock_movement_id)
        if stock_movement is None:
            return False
        session.delete(stock_movement)
        session.commit()
        return True
    

def get_products_with_category_and_supplier():
    with SessionLocal() as session:
        stmt = (
            select(
                Product,
                Category.name.label('category_name'),
                Supplier.name.label('supplier_name')
            )
            .join(Category, Product.category_id == Category.id)
            .join(Supplier, Product.supplier_id == Supplier.id)
        )
        result = session.execute(stmt)
        products_info = []
        for row in result:
            product, category_name, supplier_name = row
            products_info.append({
                'product': product,
                'category_name': category_name,
                'supplier_name': supplier_name
            })
        return products_info

def get_movements_with_product():
    with SessionLocal() as session:
        stmt = (
            select(
                StockMovement,
                Product.name.label('product_name'),
                Product.sku
            )
            .join(Product, StockMovement.product_id == Product.id)
        )
        result = session.execute(stmt)
        movements_info = []
        for row in result:
            movement, product_name, sku = row
            movements_info.append({
                'movement': movement,
                'product_name': product_name,
                'sku': sku
            })
        return movements_info

def get_products_count_by_category():
    with SessionLocal() as session:
        stmt = (
            select(
                Category.name,
                func.count(Product.id).label('product_count')
            )
            .select_from(Category)
            .outerjoin(Product, Category.id == Product.category_id)
            .group_by(Category.id, Category.name)
        )
        result = session.execute(stmt)
        counts = []
        for name, count in result:
            counts.append({'category': name, 'product_count': count})
        return counts

def get_products_count_by_supplier():
    with SessionLocal() as session:
        stmt = (
            select(
                Supplier.name,
                func.count(Product.id).label('product_count')
            )
            .select_from(Supplier)
            .outerjoin(Product, Supplier.id == Product.supplier_id)
            .group_by(Supplier.id, Supplier.name)
        )
        result = session.execute(stmt)
        counts = []
        for name, count in result:
            counts.append({'supplier': name, 'product_count': count})
        return counts

def get_current_stock_by_product():
    with SessionLocal() as session:
        in_stmt = (
            select(
                StockMovement.product_id,
                func.sum(StockMovement.quantity).label('in_quantity')
            )
            .where(StockMovement.movement_type == 'in')
            .group_by(StockMovement.product_id)
        )
        out_stmt = (
            select(
                StockMovement.product_id,
                func.sum(StockMovement.quantity).label('out_quantity')
            )
            .where(StockMovement.movement_type == 'out')
            .group_by(StockMovement.product_id)
        )

        subquery_in = in_stmt.subquery()
        subquery_out = out_stmt.subquery()

        stmt = (
            select(
                Product.id,
                Product.name,
                Product.sku,
                (func.coalesce(subquery_in.c.in_quantity, 0) -
                 func.coalesce(subquery_out.c.out_quantity, 0)).label('current_stock')
            )
            .select_from(Product)
            .outerjoin(subquery_in, Product.id == subquery_in.c.product_id)
            .outerjoin(subquery_out, Product.id == subquery_out.c.product_id)
        )
        result = session.execute(stmt)
        stock_info = []
        for product_id, name, sku, current_stock in result:
            stock_info.append({
                'product_id': product_id,
                'name': name,
                'sku': sku,
                'current_stock': current_stock or 0
            })
        return stock_info

def get_low_stock_products(threshold: int = 10) -> List[dict]:
    if not isinstance(threshold, int):
        raise TypeError(f"Параметр 'threshold' должен быть целым числом (int), получено: {type(threshold).__name__}")
    if threshold < 0:
        raise ValueError(f"Параметр 'threshold' не может быть отрицательным, получено: {threshold}")
    try:
        stock_info = get_current_stock_by_product()
        if stock_info is None:
            return []
        low_stock = [
            item for item in stock_info
            if item['current_stock'] < threshold
        ]
        return low_stock
    except Exception as e:
        print(f"Ошибка при получении списка продуктов с низким запасом: {e}")
        return []

def get_total_purchase_value():
    with SessionLocal() as session:
        stock_data = get_current_stock_by_product()
        total_value = Decimal('0.00')
        for item in stock_data:
            if item['current_stock'] > 0:
                product = session.get(Product, item['product_id'])
                if product:
                    total_value += product.purchase_price * item['current_stock']
        return total_value

def get_total_selling_value():
    with SessionLocal() as session:
        stock_data = get_current_stock_by_product()
        total_value = Decimal('0.00')
        for item in stock_data:
            if item['current_stock'] > 0:
                product = session.get(Product, item['product_id'])
                if product:
                    total_value += product.selling_price * item['current_stock']
        return total_value

def get_potential_profit():
    total_selling = get_total_selling_value()
    total_purchase = get_total_purchase_value()
    return total_selling - total_purchase

