from REPOSITORIES.admin import *

def admin_portal(admin_details):
    print("WELCOME,", admin_details[1])
    while True:
        print("1.TO VIEW YOUR PROFILE\n2.TO GO FOR MAN/EMP MANAGEMENT\n3.TO VIEW THE REPORTS\n4.TO LOG OUT")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            admin_profile(admin_details)
        elif choice == 2:
            admin_management(admin_details)
        elif choice == 3:
            admin_reports(admin_details)
        elif choice == 4:
            return
        else:
            print("INVALID CHOICE")


def admin_profile(admin_details):
    print("YOUR DETAILS")
    print("YOUR ID:", admin_details[0])
    print("YOUR NAME:", admin_details[1])
    print("YOUR PHONE NUMBER:", admin_details[2])
    print("YOUR PASSWORD:", '*' * len(admin_details[3]))

    while True:
        print("1.TO CHANGE YOUR USER NAME\n2.TO CHANGE YOUR PHONE NUMBER\n3.TO CHANGE YOUR PASSWORD\n4.TO GO BACK")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("YOUR CURRENT USERNAME:", admin_details[1])
            new_username = input("ENTER YOUR NEW USERNAME: ")
            ch_admin_name(admin_details[0], new_username)
            print("USERNAME CHANGED SUCCESSFULLY")
        elif choice == 2:
            print("YOUR CURRENT PHONE NUMBER:", admin_details[2])
            new_phonenumber = input("ENTER YOUR NEW PHONE NUMBER: ")
            ch_admin_phno(admin_details[2], new_phonenumber)
            print("PHONE NUMBER CHANGED SUCCESSFULLY")
        elif choice == 3:
            while True:
                current_pass = input("ENTER YOUR CURRENT PASSWORD: ")
                ver = admin_verify_password(admin_details[0], current_pass)
                if ver:
                    new_password = input("ENTER YOUR NEW PASSWORD: ")
                    ch_admin_password(admin_details[0], new_password)
                    print("PASSWORD CHANGED SUCCESSFULLY")
                    break
                else:
                    print("PASSWORD INCORRECT TRY AGAIN")
                    break
        elif choice == 4:
            return
        else:
            print("Invalid choice")

def admin_management(admin_details):
    while True:
        print("1. TO MANAGE MANAGERS")
        print("2. TO MANAGE EMPLOYEES")
        print("3. TO GO BACK")
        choice = int(input("ENTER YOUR CHOICE: "))
        if choice == 1:
            while True:
                print("1. TYPE '1' TO APPOINT MANAGERS ")
                print("2. TYPE '2' TO REMOVE MANAGERS")
                print("3. TYPE '3' TO VIEW MANAGERS")
                print("4. TYPE '4' TO GO BACK ")
                choice = int(input("ENTER YOUR CHOICE: "))
                if choice == 1:
                    m_name = input("ENTER THE MANAGER NAME: ")
                    m_phno = input("ENTER THE MANAGER PHONE NUMBER: ")
                    m_password = input("ENTER THE MANAGER PASSWORD: ")
                    insert_manager(m_name, m_phno, m_password)
                elif choice == 2:
                    view_managers()
                    m_id = input("ENTER MANAGER ID NUMBER: ")
                    m_name = input("ENTER THE MANAGER NAME: ")
                    remove_managers(m_id,m_name)
                elif choice == 3:
                    print("#                    THE MANAGERS                          #")
                    view_managers()
                elif choice == 4:
                    break
                else:
                    print("INVALID CHOICE")

        elif choice == 2:
            while True:
                print("1. TYPE '1' TO APPOINT EMPLOYEES ")
                print("2. TYPE '2' TO REMOVE EMPLOYEES")
                print("3. TYPE '3' TO VIEW EMPLOYEES")
                print("4. TYPE '4' TO GO BACK ")
                choice = int(input("ENTER YOUR CHOICE: "))
                if choice == 1:
                    e_name = input("ENTER THE EMPLOYEE NAME: ")
                    e_phno = input("ENTER THE EMPLOYEE PHONE NUMBER: ")
                    e_password = input("ENTER THE EMPLOYEE PASSWORD: ")
                    insert_employee(e_name, e_phno, e_password)
                elif choice == 2:
                    view_employees()
                    e_id = input("ENTER EMPLOYEE ID NUMBER: ")
                    e_name = input("ENTER THE EMPLOYEE NAME: ")
                    remove_employee(e_id,e_name)
                elif choice == 3:
                    print("#                     THE EMPLOYEES                        #")
                    view_employees()
                elif choice == 4:
                    break
                else:
                    print("INVALID CHOICE")

        elif choice == 3:
            break
        else:
            print("INVALID CHOICE")

def admin_reports(admin_details):
    pass
