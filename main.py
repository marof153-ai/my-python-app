import flet as ft
import sqlite3


def main(page: ft.Page):
    page.title = "إدارة العملاء"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # حقول الإدخال
    name_input = ft.TextField(label="اسم العميل", width=300)
    phone_input = ft.TextField(label="الهاتف", width=300)

    # قائمة لعرض النتائج
    customers_list = ft.ListView(expand=1, spacing=10, padding=20)

    # دالة جلب البيانات من القاعدة وعرضها
    def load_customers(e=None):
        customers_list.controls.clear()  # مسح القائمة الحالية
        conn = sqlite3.connect("customers.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        for row in rows:
            customers_list.controls.append(
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.PERSON),
                    title=ft.Text(row[0]),
                    subtitle=ft.Text(row[1]),
                )
            )
        conn.close()
        page.update()

    # دالة الحفظ المعدلة لتحدث القائمة تلقائياً
    def save_data(e):
        if name_input.value and phone_input.value:
            conn = sqlite3.connect("customers.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users VALUES (?, ?)", (name_input.value, phone_input.value))
            conn.commit()
            conn.close()
            name_input.value = ""
            phone_input.value = ""
            load_customers()  # تحديث القائمة بعد الحفظ
        else:
            page.snack_bar = ft.SnackBar(ft.Text("أدخل البيانات أولاً!"))
            page.snack_bar.open = True
            page.update()

    # بناء الواجهة
    page.add(
        ft.Text("مسجل العملاء الاحترافي", size=20, weight="bold"),
        name_input,
        phone_input,
        ft.Row([
            ft.ElevatedButton("حفظ", on_click=save_data, icon=ft.Icons.ADD),
            ft.ElevatedButton("تحديث القائمة", on_click=load_customers, icon=ft.Icons.REFRESH),
        ], alignment=ft.MainAxisAlignment.CENTER),
        ft.Divider(),
        ft.Text("قائمة العملاء المسجلين:"),
        customers_list
    )

    # تحميل البيانات عند فتح التطبيق لأول مرة
    load_customers()


ft.app(target=main)
