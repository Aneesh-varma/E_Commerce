import sqlite3 as sql

conn = sql.connect("./DATABASE/ecommerce.db")
c = conn.cursor()

def find_emp(emp_id,emp_pass):
    c.execute("SELECT * FROM employees WHERE employee_id = ? AND employee_password = ?", (emp_id,emp_pass))
    a = c.fetchone()
    return a


def ch_emp_name(emp_id,new_username):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE employees SET employee_name = ? WHERE employee_id = ?",(new_username,emp_id))
    conn.commit()
    conn.close()

def ch_emp_phno(old_phno,new_phno):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE employees SET employee_phno = ? WHERE employee_phno = ?",(new_phno,old_phno))
    conn.commit()
    conn.close()
    return

def emp_verify_password(emp_id,emp_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT employee_password FROM employees WHERE employee_id = ?",(emp_id,))
    a = c.fetchone()
    conn.commit()
    conn.close()
    if a[0] != emp_password:
        return False
    elif a[0] == emp_password:
        return True

def ch_emp_password(emp_id, new_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE employees SET employee_password = ? WHERE employee_id = ?", (new_password, emp_id))
    conn.commit()
    conn.close()

    return


def view_deliveries(emp_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT order_id, assigned_by, assigned_to FROM order_assignment WHERE assigned_to = ? AND status = ? """,(emp_id,"SHIPPED"))
    a = c.fetchall()
    conn.commit()
    conn.close()
    return a

def pick_order(d_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""UPDATE order_assignment SET status = ? WHERE order_id = ?""",("IN-TRANSIT",d_id))
    c.execute("""UPDATE orders SET status = ? WHERE order_id = ?""",("IN-TRANSIT",d_id))
    conn.commit()
    conn.close()

def in_transit(emp_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT order_id FROM order_assignment WHERE status = ? AND assigned_to = ? """,("IN-TRANSIT",emp_id))
    a = c.fetchall()
    conn.commit()
    conn.close()
    return a


def order_details(o_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT order_id,cust_id,cust_name,cust_phno,cust_address,status from orders WHERE order_id = ?""",(o_id,))
    o_details = c.fetchall()
    conn.commit()
    conn.close()
    return o_details




def deliver_order(d_id):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""UPDATE orders SET status = ? WHERE order_id = ?""", ("DELIVERED", d_id))
    c.execute("""UPDATE order_assignment SET status = ? WHERE order_id = ?""", ("DELIVERED", d_id))
    conn.commit()
    conn.close()

