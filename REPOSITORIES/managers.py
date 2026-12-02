import sqlite3 as sql



def find_man(man_id,man_pass):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT * FROM managers WHERE manager_id = ? AND manager_password = ?", (man_id,man_pass))
    a = c.fetchone()
    conn.commit()
    conn.close()
    return a

def ch_man_name(man_id,new_username):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE managers SET manager_name = ? WHERE manager_id = ?",(new_username,man_id))
    conn.commit()
    conn.close()

def ch_man_phno(old_phno,new_phno):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE managers SET manager_phno = ? WHERE manager_phno = ?",(new_phno,old_phno))
    conn.commit()
    conn.close()
    return

def man_verify_password(man_id,man_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT manager_password FROM managers WHERE manager_id = ?",(man_id,))
    a = c.fetchone()
    conn.commit()
    conn.close()
    if a[0] != man_password:
        return False
    elif a[0] == man_password:
        return True

def ch_man_password(man_id, new_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE managers SET manager_password = ? WHERE manager_id = ?", (new_password, man_id))
    conn.commit()
    conn.close()

    return

def electronics_management():
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT category_id FROM product_category WHERE category_name = 'ELECTRONICS' """)
    cats = c.fetchone()
    c.execute("""SELECT subcategory_id,subcategory_name FROM product_subcategory WHERE category_id = ?""",(cats[0],))
    subcats = c.fetchall()
    k = 0
    conn.commit()
    conn.close()

    while True:
        for i in subcats:
            k = k + 1
            print(f"{k}. TYPE '{k}' TO MANAGE {i[1]}")
        print("6. TYPE '6' TO GO BACK")
        manage = input("ENTER YOUR CHOICE: ")
        if manage == "1":
            print(f"YOU ARE NOW MANAGING {subcats[0][1]}")
            product_management_(subcats[0][0])
            k = 0
        elif manage == "2":
            print(f"YOU ARE NOW MANAGING {subcats[1][1]}")
            product_management_(subcats[1][0])
            k = 0
        elif manage == "3":
            print(f"YOU ARE NOW MANAGING {subcats[2][1]}")
            product_management_(subcats[2][0])
            k =0

        elif manage == "4":
            print(f"YOU ARE NOW MANAGING {subcats[3][1]}")
            product_management_(subcats[3][0])
            k=0

        elif manage == "5":
            print(f"YOU ARE NOW MANAGING {subcats[4][1]}")
            product_management_(subcats[4][0])
            k = 0

        elif manage == "6":
            break
        else:
            print('INVALID CHOICE')


def fashion_management():
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT category_id FROM product_category WHERE category_name = 'FASHION' """)
    cats = c.fetchone()
    c.execute("""SELECT subcategory_id,subcategory_name FROM product_subcategory WHERE category_id = ?""", (cats[0],))
    subcats = c.fetchall()
    k = 0
    conn.commit()
    conn.close()

    while True:
        for i in subcats:
            k = k + 1
            print(f"{k}. TYPE '{k}' TO MANAGE {i[1]}")
        print("4. TYPE '4' TO GO BACK")
        manage = input("ENTER YOUR CHOICE: ")
        if manage == "1":
            print(f"YOU ARE NOW MANAGING {subcats[0][1]}")
            product_management_(subcats[0][0])
            k = 0
        elif manage == "2":
            print(f"YOU ARE NOW MANAGING {subcats[1][1]}")
            product_management_(subcats[1][0])
            k = 0
        elif manage == "3":
            print(f"YOU ARE NOW MANAGING {subcats[2][1]}")
            product_management_(subcats[2][0])
            k = 0
        elif manage == "4":
            break
        else:
            print('INVALID CHOICE')


def kitchen_management():
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT category_id FROM product_category WHERE category_name = 'KITCHEN & HOME' """)
    cats = c.fetchone()
    c.execute("""SELECT subcategory_id,subcategory_name FROM product_subcategory WHERE category_id = ?""", (cats[0],))
    subcats = c.fetchall()
    k = 0
    conn.commit()
    conn.close()

    while True:
        for i in subcats:
            k = k + 1
            print(f"{k}. TYPE '{k}' TO MANAGE {i[1]}")
        print("6. TYPE '6' TO GO BACK")
        manage = input("ENTER YOUR CHOICE: ")
        if manage == "1":
            print(f"YOU ARE NOW MANAGING {subcats[0][1]}")
            product_management_(subcats[0][0])
            k = 0
        elif manage == "2":
            print(f"YOU ARE NOW MANAGING {subcats[1][1]}")
            product_management_(subcats[1][0])
            k = 0
        elif manage == "3":
            print(f"YOU ARE NOW MANAGING {subcats[2][1]}")
            product_management_(subcats[2][0])
            k = 0

        elif manage == "4":
            print(f"YOU ARE NOW MANAGING {subcats[3][1]}")
            product_management_(subcats[3][0])
            k = 0

        elif manage == "5":
            print(f"YOU ARE NOW MANAGING {subcats[4][1]}")
            product_management_(subcats[4][0])
            k = 0

        elif manage == "6":
            break
        else:
            print('INVALID CHOICE')



def product_management_(subcats):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()

    c.execute('''SELECT * FROM products WHERE subcategory_id = ?''', (subcats,))
    prods = c.fetchall()
    for i in prods:
        print(i)

    while True:
        print(" ")
        print("TYPE '1' TO CHANGE THE PRODUCT NAME")
        print("TYPE '2' TO CHANGE THE PRODUCT PRICE")
        print("TYPE '3' TO CHANGE THE PRODUCT DESCRIPTION")
        print("TYPE '4' TO CHANGE THE QUANTITY")
        print("TYPE '5' TO GO BACK")

        choice = input("ENTER YOUR CHOICE: ")
        if choice == "1":
            print(" ")
            p_id = input("ENTER THE PRODUCT ID TO CHANGE THE PRODUCT NAME: ")
            c.execute("""SELECT product_name FROM products WHERE product_id = ?""",(p_id,))
            p_name = str(c.fetchone())
            print(" ")
            print("CURRENT PRODUCT NAME: ",p_name)
            p_input = input("ENTER THE NEW PRODUCT NAME: ")
            c.execute("""UPDATE products SET product_name = ? WHERE product_id = ?""",(p_input,p_id))
            conn.commit()

        elif choice == "2":
            print(" ")
            p_id = input("ENTER THE PRODUCT ID TO CHANGE THE PRODUCT DESCRIPTION: ")
            c.execute("""SELECT price FROM products WHERE product_id = ?""", (p_id,))
            p_price = str(c.fetchone())
            print(" ")
            print("CURRENT PRODUCT PRICE: ", p_price)
            p_input = int(input("ENTER THE NEW PRODUCT PRICE: "))
            c.execute("""UPDATE products SET price = ? WHERE product_id = ?""", (p_input, p_id))
            conn.commit()

        elif choice == "3":
            print(" ")
            p_id = input("ENTER THE PRODUCT ID TO CHANGE THE PRODUCT PRICE: ")
            c.execute("""SELECT description FROM products WHERE product_id = ?""", (p_id,))
            p_desc = str(c.fetchone())
            print(" ")
            print("CURRENT PRODUCT DESCRIPTION: ", p_desc)
            p_input = input("ENTER THE NEW PRODUCT DESCRIPTION: ")
            c.execute("""UPDATE products SET description = ? WHERE product_id = ?""", (p_input, p_id))
            conn.commit()

        elif choice == "4":
            print(" ")
            p_id = input("ENTER THE PRODUCT ID TO CHANGE THE PRODUCT QUANTITY: ")
            c.execute("""SELECT qnt FROM products WHERE product_id = ?""", (p_id,))
            p_qnt = str(c.fetchone())
            print(" ")
            print("CURRENT PRODUCT QUANTITY: ", p_qnt)
            p_input = int(input("ENTER THE NEW PRODUCT QUANTITY: "))
            c.execute("""UPDATE products SET qnt = ? WHERE product_id = ?""", (p_input, p_id))
            conn.commit()

        elif choice == "5":
            break
        else:
            print('INVALID CHOICE')


    conn.commit()
    conn.close()


def orders_view():
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()

    c.execute("SELECT * FROM orders WHERE status = ?",("ORDER PLACED",))
    orders = c.fetchall()
    conn.commit()
    conn.close()
    return orders

def order_assignment(order_id,man_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    print(" ")
    print("#              AVAILABLE DELIVERY PARTNERS                    #")
    print(" ")
    c.execute("SELECT * FROM employees")
    d_partners = c.fetchall()
    for i in d_partners:
        print(i)
    d_id = input('ENTER THE DELIVERY PARTNER ID TO ASSIGN THE ORDER: ')
    c.execute("""INSERT INTO order_assignment VALUES(?,?,?,?)""",(order_id,man_id,d_id,"SHIPPED"))
    print(f'ORDER ID: {order_id}, ASSIGNED SUCCESSFULLY TO THE DELIVERY PARTNER')
    print(" ")
    c.execute("""UPDATE orders SET status = ?""",("SHIPPED",))
    conn.commit()
    conn.close()
    return

def order_status(man_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    print("#                     YOUR ASSIGNED ORDER STATUS                              #")
    c.execute("""SELECT * FROM order_assignment WHERE assigned_by = ?""", (man_id,))
    s_id = c.fetchall()
    conn.commit()
    conn.close()
    return s_id





