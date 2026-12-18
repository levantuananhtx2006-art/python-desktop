from typing import List, Optional
from db import get_connection
from models import User, Category, Product, Order, OrderItem


class UserDAO:
    def create(self, user: User) -> int:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO users (email, password, role) VALUES (?, ?, ?)",
                (user.email, user.password, user.role),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[User]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT id, email, password, role FROM users ORDER BY id"
            ).fetchall()
            return [
                User(
                    id=r["id"],
                    email=r["email"],
                    password=r["password"],
                    role=r["role"],
                )
                for r in rows
            ]

    def get_by_id(self, user_id: int) -> Optional[User]:
        with get_connection() as conn:
            r = conn.execute(
                "SELECT id, email, password, role FROM users WHERE id = ?",
                (user_id,),
            ).fetchone()
            if not r:
                return None
            return User(r["id"], r["email"], r["password"], r["role"])

    def update(self, user: User) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE users SET email = ?, password = ?, role = ? WHERE id = ?",
                (user.email, user.password, user.role, user.id),
            )
            conn.commit()

    def delete(self, user_id: int) -> None:
        with get_connection() as conn:
            conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
            conn.commit()


class CategoryDAO:
    def create(self, category: Category) -> int:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO categories (name, thumbnail) VALUES (?, ?)",
                (category.name, category.thumbnail),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[Category]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT id, name, thumbnail FROM categories ORDER BY id"
            ).fetchall()
            return [
                Category(id=r["id"], name=r["name"], thumbnail=r["thumbnail"])
                for r in rows
            ]

    def get_by_id(self, category_id: int) -> Optional[Category]:
        with get_connection() as conn:
            r = conn.execute(
                "SELECT id, name, thumbnail FROM categories WHERE id = ?",
                (category_id,),
            ).fetchone()
            if not r:
                return None
            return Category(r["id"], r["name"], r["thumbnail"])

    def update(self, category: Category) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE categories SET name = ?, thumbnail = ? WHERE id = ?",
                (category.name, category.thumbnail, category.id),
            )
            conn.commit()

    def delete(self, category_id: int) -> None:
        with get_connection() as conn:
            conn.execute("DELETE FROM categories WHERE id = ?", (category_id,))
            conn.commit()


class ProductDAO:
    def create(self, product: Product) -> int:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO products (name, description, price, quantity, view, category_id)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    product.name,
                    product.description,
                    product.price,
                    product.quantity,
                    product.view,
                    product.category_id,
                ),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[Product]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT id, name, description, price, quantity, view, category_id, created_at
                FROM products ORDER BY id
                """
            ).fetchall()
            return [
                Product(
                    id=r["id"],
                    name=r["name"],
                    price=r["price"],
                    quantity=r["quantity"],
                    view=r["view"],
                    description=r["description"],
                    category_id=r["category_id"],
                    created_at=r["created_at"],
                )
                for r in rows
            ]

    def get_by_id(self, product_id: int) -> Optional[Product]:
        with get_connection() as conn:
            r = conn.execute(
                """
                SELECT id, name, description, price, quantity, view, category_id, created_at
                FROM products WHERE id = ?
                """,
                (product_id,),
            ).fetchone()
            if not r:
                return None
            return Product(
                id=r["id"],
                name=r["name"],
                price=r["price"],
                quantity=r["quantity"],
                view=r["view"],
                description=r["description"],
                category_id=r["category_id"],
                created_at=r["created_at"],
            )

    def update(self, product: Product) -> None:
        with get_connection() as conn:
            conn.execute(
                """
                UPDATE products
                SET name = ?, description = ?, price = ?, quantity = ?, view = ?, category_id = ?
                WHERE id = ?
                """,
                (
                    product.name,
                    product.description,
                    product.price,
                    product.quantity,
                    product.view,
                    product.category_id,
                    product.id,
                ),
            )
            conn.commit()

    def delete(self, product_id: int) -> None:
        with get_connection() as conn:
            conn.execute("DELETE FROM products WHERE id = ?", (product_id,))
            conn.commit()


class OrderDAO:
    def create(self, order: Order) -> int:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO orders (code, status, user_id) VALUES (?, ?, ?)",
                (order.code, order.status, order.user_id),
            )
            conn.commit()
            return cur.lastrowid

    def get_all(self) -> List[Order]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT id, code, status, user_id, created_at FROM orders ORDER BY id"
            ).fetchall()
            return [
                Order(
                    id=r["id"],
                    code=r["code"],
                    user_id=r["user_id"],
                    status=r["status"],
                    created_at=r["created_at"],
                )
                for r in rows
            ]

    def get_by_id(self, order_id: int) -> Optional[Order]:
        with get_connection() as conn:
            r = conn.execute(
                "SELECT id, code, status, user_id, created_at FROM orders WHERE id = ?",
                (order_id,),
            ).fetchone()
            if not r:
                return None
            return Order(
                id=r["id"],
                code=r["code"],
                user_id=r["user_id"],
                status=r["status"],
                created_at=r["created_at"],
            )

    def update(self, order: Order) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE orders SET code = ?, status = ?, user_id = ? WHERE id = ?",
                (order.code, order.status, order.user_id, order.id),
            )
            conn.commit()

    def delete(self, order_id: int) -> None:
        with get_connection() as conn:
            conn.execute("DELETE FROM orders WHERE id = ?", (order_id,))
            conn.commit()


class OrderItemDAO:
    def create(self, item: OrderItem) -> int:
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO order_items (quantity, price, order_id, product_id)
                VALUES (?, ?, ?, ?)
                """,
                (item.quantity, item.price, item.order_id, item.product_id),
            )
            conn.commit()
            return cur.lastrowid

    def get_by_order(self, order_id: int) -> List[OrderItem]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT id, quantity, price, order_id, product_id
                FROM order_items WHERE order_id = ? ORDER BY id
                """,
                (order_id,),
            ).fetchall()
            return [
                OrderItem(
                    id=r["id"],
                    order_id=r["order_id"],
                    product_id=r["product_id"],
                    quantity=r["quantity"],
                    price=r["price"],
                )
                for r in rows
            ]

    def update(self, item: OrderItem) -> None:
        with get_connection() as conn:
            conn.execute(
                """
                UPDATE order_items
                SET quantity = ?, price = ?, order_id = ?, product_id = ?
                WHERE id = ?
                """,
                (item.quantity, item.price, item.order_id, item.product_id, item.id),
            )
            conn.commit()

    def delete(self, item_id: int) -> None:
        with get_connection() as conn:
            conn.execute("DELETE FROM order_items WHERE id = ?", (item_id,))
            conn.commit()