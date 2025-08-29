from tkinter import *
import pymysql

root = Tk()
root.minsize(500, 500)
root.title("crud operation")
root.configure(bg="#fff8e7")

# functionality
id = IntVar()
category = StringVar()
status = StringVar()


def output(msg):
    box.insert(END, msg + "\n")
    box.see(END)


def open_add_window():
    add = Toplevel()
    add.title("Add Entry")
    add.minsize(300, 200)
    add.configure(bg="#f5f5f5")

    l1 = Label(add, text="ID", bg="#f5f5f5", fg="#000000")
    l1.pack()
    e1 = Entry(add, bg="#ffffff")
    e1.pack()

    l2 = Label(add, text="Category", bg="#f5f5f5", fg="#000000")
    l2.pack()
    e2 = Entry(add, bg="#ffffff")
    e2.pack()

    l3 = Label(add, text="Status", bg="#f5f5f5", fg="#000000")
    l3.pack()
    e3 = Entry(add, bg="#ffffff")
    e3.pack()

    def add_data():
        id_val = e1.get()
        category_val = e2.get()
        status_val = e3.get()
        con = pymysql.connect(host="localhost", user="root", password="", database="crud")
        cursor = con.cursor()
        cursor.execute("INSERT INTO user(id, category, status) VALUES (%s, %s, %s)", (id_val, category_val, status_val))
        con.commit()
        con.close()
        output("data added successfully")
        add.destroy()

    B1 = Button(add, text="Submit", bg="#4682B4", fg="white", command=add_data)
    B1.pack(pady=5)


def open_show_window():
    con = pymysql.connect(host="localhost", user="root", password="", database="crud")
    cursor = con.cursor()
    cursor.execute("SELECT * FROM user")
    data = cursor.fetchall()
    con.close()

    output("------ All Records ------")
    for i in data:
        output(f"id={i[0]}, category={i[1]}, status={i[2]}")
    output("-------------------------")


def open_delete_window():
    delete = Toplevel()
    delete.title("Delete Entry")
    delete.minsize(300, 200)
    delete.configure(bg="#f5f5f5")

    l1 = Label(delete, text="Enter ID to Delete", bg="#f5f5f5", fg="#000000")
    l1.pack()
    e1 = Entry(delete, bg="#ffffff")
    e1.pack()

    l2 = Label(delete, text="Category", bg="#f5f5f5", fg="#000000")
    l2.pack()
    e2 = Entry(delete, bg="#ffffff")
    e2.pack()

    l3 = Label(delete, text="Status", bg="#f5f5f5", fg="#000000")
    l3.pack()
    e3 = Entry(delete, bg="#ffffff")
    e3.pack()

    def delete_data():
        id_val = e1.get()
        con = pymysql.connect(host="localhost", user="root", password="", database="crud")
        cursor = con.cursor()
        cursor.execute("DELETE FROM user WHERE id = %s", (id_val,))
        con.commit()
        con.close()
        output("data delete successfully")
        delete.destroy()

    b1 = Button(delete, text="Delete", bg="#4682B4", fg="white", command=delete_data)
    b1.pack(pady=10)


def open_update_window():
    update = Toplevel()
    update.title("Update Entry")
    update.minsize(300, 200)
    update.configure(bg="#f5f5f5")

    L1 = Label(update, text="Enter ID", bg="#f5f5f5", fg="#000000")
    L1.pack()
    e1 = Entry(update, bg="#ffffff")
    e1.pack()

    l2 = Label(update, text="New Category", bg="#f5f5f5", fg="#000000")
    l2.pack()
    e2 = Entry(update, bg="#ffffff")
    e2.pack()

    l3 = Label(update, text="New Status", bg="#f5f5f5", fg="#000000")
    l3.pack()
    e3 = Entry(update, bg="#ffffff")
    e3.pack()

    def update_data():
        id_val = e1.get()
        category_val = e2.get()
        status_val = e3.get()
        con = pymysql.connect(host="localhost", user="root", password="", database="crud")
        cursor = con.cursor()
        cursor.execute("UPDATE user SET category = %s, status = %s WHERE id = %s", (category_val, status_val, id_val))
        con.commit()
        con.close()
        output("data updated successfully")
        update.destroy()

    b1 = Button(update, text="Update", bg="#4682B4", fg="white", command=update_data)
    b1.pack(pady=10)


middle = Frame(root, bg="#e0f7fa")
middle.place(x=101, y=51, width=300, height=370)

l1 = Label(root, text="crud operation", bg="#f5f5f5")
l1.pack()

l2 = Label(root, text="developed by -  Danish", bg="#f5f5f5", fg="#000000")
l2.place(x=170, y=460)

b1 = Button(middle, text="Add", width=10, bg="#4682B4", fg="white", command=open_add_window)
b1.place(x=100, y=30)

b2 = Button(middle, text="Show", width=10, bg="#4682B4", fg="white", command=open_show_window)
b2.place(x=100, y=80)

b3 = Button(middle, text="Delete", width=10, bg="#4682B4", fg="white", command=open_delete_window)
b3.place(x=100, y=130)

b4 = Button(middle, text="Update", width=10, bg="#4682B4", fg="white", command=open_update_window)
b4.place(x=100, y=180)

l3 = Label(middle, text="Output Screen", bg="#e0f7fa")
l3.place(x=90, y=230)

box = Text(middle, width=35, height=8)
box.place(x=5, y=250)

root.mainloop()