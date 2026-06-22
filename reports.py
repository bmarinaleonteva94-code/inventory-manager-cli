from database import SessionLocal
from models import Product, Category, Supplier, StockMovement
from sqlalchemy import func, and_
from decimal import Decimal

def get_products_with_category_and_supplier() -> list:
    with SessionLocal() as session:
        stmt = (
            session.query(
                Product.id,
                Product.name,
                Product.sku,
                Category.name.label('category_name'),
                Supplier.name.label('supplier_name'),
                Product.purchase_price,
                Product.selling_price,
                Product.is_active
            )
            .join(Category, Product.category_id == Category.id)
            .outerjoin(Supplier, Product.supplier_id == Supplier.id)
        )
        return stmt.all()

def get_movements_with_product() -> list:
    with SessionLocal() as session:
        stmt = (
            session.query(
                StockMovement.created_at,
                Product.name.label('product_name'),
                Product.sku,
                StockMovement.movement_type,
                StockMovement.quantity,
                StockMovement.comment
            )
            .join(Product, StockMovement.product_id == Product.id)
            .order_by(StockMovement.created_at.desc())
        )
        return stmt.all()

def get_products_count_by_category() -> list:
    with SessionLocal() as session:
        stmt = (
            session.query(
                Category.name,
                func.count(Product.id).label('product_count')
            )
            .outerjoin(Product, Category.id == Product.category_id)
            .group_by(Category.id, Category.name)
        )
        return stmt.all()

def get_products_count_by_supplier() -> list:
    with SessionLocal() as session:
        stmt = (
            session.query(
                Supplier.name,
                func.count(Product.id).label('product_count')
            )
            .outerjoin(Product, Supplier.id == Product.supplier_id)
            .group_by(Supplier.id, Supplier.name)
        )
        return stmt.all()

def get_current_stock_by_product() -> list:
    with SessionLocal() as session:
        in_subq = (
            session.query(
                StockMovement.product_id,
                func.sum(StockMovement.quantity).label('in_total')
            )
            .filter(StockMovement.movement_type == 'IN')
            .group_by(StockMovement.product_id)
            .subquery()
        )

        out_subq = (
            session.query(
                StockMovement.product_id,
                func.sum(StockMovement.quantity).label('out_total')
            )
            .filter(StockMovement.movement_type.in_(['OUT', 'ADJUST']))
            .group_by(StockMovement.product_id)
            .subquery()
        )

        stmt = (
            session.query(
                Product.id,
                Product.name,
                Product.sku,
                (func.coalesce(in_subq.c.in_total, 0) -
                 func.coalesce(out_subq.c.out_total, 0)).label('current_stock')
            )
            .outerjoin(in_subq, Product.id == in_subq.c.product_id)
            .outerjoin(out_subq, Product.id == out_subq.c.product_id)
        )
        return stmt.all()

def get_low_stock_products() -> list:
    stock_data = get_current_stock_by_product()
    low_stock = []
    with SessionLocal() as session:
        for item in stock_data:
            product = session.get(Product, item.id)
            if product and item.current_stock <= product.min_quantity:
                low_stock.append({
                    'product_name': product.name,
                    'current_stock': item.current_stock,
                    'min_quantity': product.min_quantity
                })
    return low_stock

def get_total_purchase_value() -> Decimal:
    total = Decimal('0.00')
    stock_data = get_current_stock_by_product()
    with SessionLocal() as session:
        for item in stock_data:
            if item.current_stock > 0:
                product = session.get(Product, item.id)
                if product:
                    total += product.purchase_price * item.current_stock
    return total

def get_total_selling_value() -> Decimal:
    total = Decimal('0.00')
    stock_data = get_current_stock_by_product()
    with SessionLocal() as session:
        for item in stock_data:
            if item.current_stock > 0:
                product = session.get(Product, item.id)
                if product:
                    total += product.selling_price * item.current_stock
    return total

def get_potential_profit() -> Decimal:
    return get_total_selling_value() - get_total_purchase_value()