import uuid
from datetime import date, datetime
from sqlalchemy import create_engine, Column, Integer, String, Numeric, Date, DateTime, ForeignKey, func, CheckConstraint, Boolean
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.dialects.postgresql import UUID

Base = declarative_base()

class Item(Base):
    __tablename__ = 'items'

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, nullable=False)
    name = Column(String, nullable=False)
    item_type = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint(
            "item_type IN ('Продукция', 'Материалы', 'Операция')",
            name="chk_item_type"
        ),
    )

    specifications = relationship("Specification", back_populates="item", cascade="all, delete-orphan")
    prices = relationship("Price", back_populates="item", cascade="all, delete-orphan")
    cost_prices = relationship("CostPrice", back_populates="item", cascade="all, delete-orphan")
    production_orders = relationship("ProductionOrder", back_populates="item", cascade="all, delete-orphan")
    customer_order_items = relationship("CustomerOrderItem", back_populates="item")


class Customer(Base):
    __tablename__ = 'counterparts'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    inn = Column(String)
    address = Column(String)
    phone = Column(String)
    type = Column(String)
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint(
            "customer_type IN ('Покупатель', 'Поставщик')",
            name="chk_customer_type"
        ),
    )

    orders = relationship("CustomerOrder", back_populates="Customer", cascade="all, delete-orphan")


class CustomerOrder(Base):
    __tablename__ = 'customer_order'

    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String, unique=True, nullable=False)
    order_date = Column(Date, nullable=False)
    customer_id = Column(Integer, ForeignKey('counterparts.id'))
    executor_id = Column(Integer, ForeignKey('users.user_id'))
    total_amount = Column(Numeric(10, 2), default=0.0)
    created_at = Column(DateTime, server_default=func.now())

    customer = relationship("Counterparts", back_populates="orders")
    executor = relationship("User", back_populates="customer_orders")
    items = relationship("CounterpartsOrderItem", back_populates="order", cascade="all, delete-orphan")


class CustomerOrderItem(Base):
    __tablename__ = 'customer_order_item'

    id = Column(Integer, primary_key=True, index=True)
    customer_order_id = Column(Integer, ForeignKey('customer_order.id'))
    item_id = Column(Integer, ForeignKey('items.id'))
    quantity = Column(Numeric(10, 2), default=1.0)
    unit_price = Column(Numeric(10, 2), default=0.0)
    discount = Column(Numeric(10, 2), default=0.0)

    order = relationship("CustomerOrder", back_populates="items")
    item = relationship("Item", back_populates="customer_order_items")


class ProductionOrderItem(Base):
    """Продукция в заказе на производство."""
    __tablename__ = "production_order_items"

    order_item_id = Column(
        UUID(as_uuid=True), primary_key=True, default=func.gen_random_uuid()
    )
    production_order_id = Column(
        UUID(as_uuid=True),
        ForeignKey("production_orders.order_id", ondelete="CASCADE"),
        nullable=False,
    )
    product_id = Column(
        UUID(as_uuid=True),
        ForeignKey("products.product_id", ondelete="RESTRICT"),
        nullable=False,
    )
    quantity = Column(Numeric(10, 2), nullable=False)
    completed_quantity = Column(Numeric(10, 2), nullable=False, server_default="0.00")
    unit_price = Column(Numeric(10, 2), nullable=False)
    total_price = Column(Numeric(12, 2), nullable=False)

    __table_args__ = (
        CheckConstraint("quantity > 0", name="chk_prod_order_qty_positive"),
        CheckConstraint("completed_quantity >= 0", name="chk_prod_order_completed_non_negative"),
        CheckConstraint("unit_price >= 0", name="chk_prod_order_unit_price_non_negative"),
        CheckConstraint("total_price >= 0", name="chk_prod_order_total_price_non_negative"),
    )

    production_order = relationship("ProductionOrder", back_populates="items")
    product = relationship("Product", back_populates="prod_order_items")


class Price(Base):
    __tablename__ = 'price'

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey('items.id'))
    price = Column(Numeric(10, 2), nullable=False)
    effective_date = Column(Date, nullable=False, default=date.today)

    item = relationship("Item", back_populates="prices")
    cost_prices = relationship("CostPrice", back_populates="price", cascade="all, delete-orphan")


class CostPrice(Base):
    __tablename__ = 'cost_price'

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey('items.id'))
    price_id = Column(Integer, ForeignKey('price.id'))
    cost_price = Column(Numeric(10, 2), nullable=False)

    item = relationship("Item", back_populates="cost_prices")
    price = relationship("Price", back_populates="cost_prices")


class ProductionOrder(Base):
    __tablename__ = 'production_orders'

    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String(50), unique=True, nullable=False)
    order_date = Column(Date, nullable=False)
    subdivision = Column(String(100))
    status = Column(String(20), nullable=False, server_default='Новый')
    item_id = Column(Integer, ForeignKey('items.id'))
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint(
            "status IN ('Новый', 'В работе', 'Завершён', 'Отменён')",
            name="chk_production_status"
        ),
    )

    item = relationship("Item", back_populates="production_orders")
    customer_order_id = relationship("CustomerOrder", back_populates="production_orders")


class Specification(Base):
    __tablename__ = 'specifications'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    item_id = Column(Integer, ForeignKey('items.id'))
    material_id = Column(Integer, ForeignKey('items.id'))
    quantity = Column(Numeric(10, 2))
    operation_time = Column(Numeric(10, 2))

    item = relationship("Item", foreign_keys=[item_id], back_populates="specifications")
    material = relationship("Item", foreign_keys=[material_id])


class User(Base):
    __tablename__ = 'users'

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    login = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, server_default="Пользователь")
    is_blocked = Column(Boolean, nullable=False, server_default="false")
    failed_attempts = Column(Integer, nullable=False, server_default="0")
    blocked_until = Column(DateTime)
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        CheckConstraint(
            "role IN ('Администратор', 'Пользователь')",
            name="chk_user_role"
        ),
    )

    notes = relationship("Note", back_populates="user")
    customer_orders = relationship("CustomerOrder", back_populates="executor")

    @property
    def is_authenticated(self):
        return True

    @property
    def is_active(self):
        return not self.is_blocked

    @property
    def is_anonymous(self):
        return False

    def get_id(self):
        return str(self.user_id)


class Note(Base):
    __tablename__ = 'notes'

    note_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    content = Column(String, nullable=False)
    id_user = Column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="notes")