import tkinter as tk
from tkinter import ttk, messagebox
from db import init_db
from models import User, Category, Product
from dao import UserDAO, CategoryDAO, ProductDAO


class EshopDesktopApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("ESHOP - Desktop (DAO)")
        self.root.geometry("820x480")

        init_db()
        self.user_dao = UserDAO()
        self.cat_dao = CategoryDAO()
        self.prod_dao = ProductDAO()

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=8, pady=8)

        self.tab_users = ttk.Frame(notebook)
        self.tab_cats = ttk.Frame(notebook)
        self.tab_prods = ttk.Frame(notebook)

        notebook.add(self.tab_users, text="Users")
        notebook.add(self.tab_cats, text="Categories")
        notebook.add(self.tab_prods, text="Products")

        self._build_users_tab()
        self._build_cats_tab()
        self._build_prods_tab()
        self.refresh_all()

    def _build_users_tab(self):
        form = ttk.Frame(self.tab_users)
        form.pack(fill="x", pady=6)

        self.email_var = tk.StringVar()
        self.pass_var = tk.StringVar()
        self.role_var = tk.StringVar(value="user")

        ttk.Entry(form, textvariable=self.email_var, width=26).pack(side="left", padx=4)
        ttk.Entry(form, textvariable=self.pass_var, width=18).pack(side="left", padx=4)
        ttk.Combobox(form, textvariable=self.role_var, values=["admin", "user"], width=10).pack(side="left", padx=4)
        ttk.Button(form, text="Thêm User", command=self.add_user).pack(side="left", padx=6)

        self.users_tree = ttk.Treeview(self.tab_users, columns=("id", "email", "role"), show="headings")
        for col, text in [("id", "ID"), ("email", "Email"), ("role", "Role")]:
            self.users_tree.heading(col, text=text)
        self.users_tree.pack(fill="both", expand=True)

    def _build_cats_tab(self):
        form = ttk.Frame(self.tab_cats)
        form.pack(fill="x", pady=6)

        self.cat_name_var = tk.StringVar()
        self.cat_thumb_var = tk.StringVar()

        ttk.Entry(form, textvariable=self.cat_name_var, width=26).pack(side="left", padx=4)
        ttk.Entry(form, textvariable=self.cat_thumb_var, width=26).pack(side="left", padx=4)
        ttk.Button(form, text="Thêm Category", command=self.add_category).pack(side="left", padx=6)

        self.cats_tree = ttk.Treeview(self.tab_cats, columns=("id", "name", "thumbnail"), show="headings")
        for col, text in [("id", "ID"), ("name", "Name"), ("thumbnail", "Thumbnail")]:
            self.cats_tree.heading(col, text=text)
        self.cats_tree.pack(fill="both", expand=True)

    def _build_prods_tab(self):
        form = ttk.Frame(self.tab_prods)
        form.pack(fill="x", pady=6)

        self.prod_name_var = tk.StringVar()
        self.prod_price_var = tk.StringVar()
        self.prod_qty_var = tk.StringVar(value="10")

        ttk.Entry(form, textvariable=self.prod_name_var, width=26).pack(side="left", padx=4)
        ttk.Entry(form, textvariable=self.prod_price_var, width=16).pack(side="left", padx=4)
        ttk.Entry(form, textvariable=self.prod_qty_var, width=10).pack(side="left", padx=4)
        ttk.Button(form, text="Thêm Product", command=self.add_product).pack(side="left", padx=6)

        self.prods_tree = ttk.Treeview(self.tab_prods, columns=("id", "name", "price", "qty"), show="headings")
        for col, text in [("id", "ID"), ("name", "Name"), ("price", "Price"), ("qty", "Quantity")]:
            self.prods_tree.heading(col, text=text)
        self.prods_tree.pack(fill="both", expand=True)

    def add_user(self):
        if not self.email_var.get().strip() or not self.pass_var.get().strip():
            messagebox.showwarning("Thiếu dữ liệu", "Nhập email và password.")
            return
        self.user_dao.create(User(None, self.email_var.get().strip(), self.pass_var.get().strip(), self.role_var.get().strip() or "user"))
        self.email_var.set("")
        self.pass_var.set("")
        self.refresh_all()

    def add_category(self):
        if not self.cat_name_var.get().strip():
            messagebox.showwarning("Thiếu dữ liệu", "Nhập tên danh mục.")
            return
        self.cat_dao.create(Category(None, self.cat_name_var.get().strip(), self.cat_thumb_var.get().strip() or None))
        self.cat_name_var.set("")
        self.cat_thumb_var.set("")
        self.refresh_all()

    def add_product(self):
        try:
            price = float(self.prod_price_var.get().strip())
            qty = int(self.prod_qty_var.get().strip())
        except ValueError:
            messagebox.showwarning("Sai định dạng", "Price phải là số, Quantity là số nguyên.")
            return
        cats = self.cat_dao.get_all()
        cat_id = cats[0].id if cats else None
        self.prod_dao.create(Product(None, self.prod_name_var.get().strip(), price, qty, 0, None, cat_id))
        self.prod_name_var.set("")
        self.prod_price_var.set("")
        self.refresh_all()

    def refresh_all(self):
        for tree in (self.users_tree, self.cats_tree, self.prods_tree):
            for row in tree.get_children():
                tree.delete(row)

        for u in self.user_dao.get_all():
            self.users_tree.insert("", "end", values=(u.id, u.email, u.role))
        for c in self.cat_dao.get_all():
            self.cats_tree.insert("", "end", values=(c.id, c.name, c.thumbnail or ""))
        for p in self.prod_dao.get_all():
            self.prods_tree.insert("", "end", values=(p.id, p.name, p.price, p.quantity))


if __name__ == "__main__":
    root = tk.Tk()
    EshopDesktopApp(root)
    root.mainloop()
