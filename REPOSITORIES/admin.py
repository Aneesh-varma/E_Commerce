import sqlite3 as sql



def find_admin(admin_id,admin_pass):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT * FROM admins WHERE admin_id = ? AND admin_password = ?", (admin_id,admin_pass))
    a = c.fetchone()
    conn.commit()
    conn.close()
    return a



def ch_admin_name(admin_id,new_username):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE admins SET admin_name = ? WHERE admin_id = ?",(new_username,admin_id))
    conn.commit()
    conn.close()


def ch_admin_phno(old_phno,new_phno):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE admins SET admin_phno = ? WHERE admin_phno = ?",(new_phno,old_phno))
    conn.commit()
    conn.close()


def admin_verify_password(admin_id,admin_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("SELECT admin_password FROM admins WHERE admin_id = ?",(admin_id,))
    a = c.fetchone()
    conn.commit()
    conn.close()
    if a[0] != admin_password:
        return False
    elif a[0] == admin_password:
        return True


def ch_admin_password(admin_id, new_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("UPDATE admins SET admin_password = ? WHERE admin_id = ?", (new_password, admin_id))
    conn.commit()
    conn.close()


def insert_manager(m_name, m_phno, m_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""INSERT INTO managers(manager_name,manager_phno,manager_password) VALUES(?,?,?)""", (m_name, m_phno, m_password))
    conn.commit()
    conn.close()
    print("MANAGER ADDED SUCCESSFULLY")


def insert_employee(e_name, e_phno, e_password):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""INSERT INTO employees(employee_name,employee_phno,employee_password) VALUES(?,?,?)""", (e_name, e_phno, e_password))
    conn.commit()
    conn.close()
    print("EMPLOYEE ADDED SUCCESSFULLY")


def view_managers():
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT * FROM managers """)
    a = c.fetchall()
    for i in a:
        print(i)
    conn.commit()
    conn.close()



def remove_managers(m_id,m_name):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT * FROM managers """)
    a = c.fetchall()
    for i in a:
        print(i)
    c.execute("""DELETE FROM managers WHERE manager_id = ? AND manager_name = ?""",
              (m_id,m_name))
    conn.commit()
    conn.close()
    print("MANAGER REMOVED SUCCESSFULLY")




def view_employees():
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""SELECT * FROM employees """)
    a = c.fetchall()
    for i in a:
        print(i)
    conn.commit()
    conn.close()

def remove_employee(e_id,e_name):
    conn = sql.connect("./DATABASE/ecommerce.db")
    c = conn.cursor()
    c.execute("""DELETE FROM employees WHERE employee_id = ? AND employee_name = ?""",
              (e_id, e_name))
    conn.commit()
    conn.close()
    print("EMPLOYEE REMOVED SUCCESSFULLY")

