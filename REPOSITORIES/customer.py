import sqlite3 as sql



def find_cus(cus_phno,cus_pass):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT * FROM customers WHERE cust_phno = ? AND cust_password = ?", (cus_phno,cus_pass))
    a = c.fetchone()
    conn.close()
    return a

def insert_cus(cus_name,cus_phno,cus_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("INSERT INTO customers (cust_name,cust_phno,cust_password) VALUES(?,?,?)",(cus_name,cus_phno,cus_password))
    c.execute("SELECT * FROM customers WHERE cust_name = ?",(cus_name,))
    a = c.fetchone()
    conn.commit()
    conn.close()
    return a

def ch_cust_name(cust_id,new_username):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE customers SET cust_name = ? WHERE cust_id = ?",(new_username,cust_id))
    conn.commit()
    conn.close()


def ch_cust_phno(old_phno,new_phno):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE customers SET cust_phno = ? WHERE cust_phno = ?",(new_phno,old_phno))
    conn.commit()
    conn.close()


def ch_verify_password(cust_id,cust_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT cust_password FROM customers WHERE cust_id = ?",(cust_id,))
    a = c.fetchone()
    conn.commit()
    conn.close()
    if a[0] != cust_password:
        return False
    elif a[0] == cust_password:
        return True


def ch_cust_password(cust_id, new_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE customers SET cust_password = ? WHERE cust_id = ?", (new_password, cust_id))
    conn.commit()
    conn.close()


def ch_cust_address(cust_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT cust_addresses FROM cust_addresses WHERE cust_id = ?",(cust_id,))
    c_address=c.fetchone()
    print("YOUR CURRENT ADDRESS: ", c_address[0])
    new_address = input("ENTER YOUR NEW ADDRESS: ")
    c.execute("""UPDATE cust_addresses SET cust_addresses = ? WHERE cust_id = ?""",(new_address,cust_id))
    conn.commit()
    conn.close()


def o_history(cust_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT * FROM orders WHERE cust_id = ?""",(cust_id,))
    orders=c.fetchall()

    conn.close()
    conn.close()
    return orders


def delivery_partner(o_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT assigned_to FROM order_assignment WHERE order_id = ?""",(o_id,))
    a = c.fetchone()
    c.execute("""SELECT employee_name,employee_phno FROM employees WHERE employee_id = ?""",(a[0],))
    b = c.fetchone()
    conn.commit()
    conn.close()
    return b



