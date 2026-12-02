from REPOSITORIES.employee import *

def employee_portal(emp_details):
    print("WELCOME,", emp_details[1])

    while True:
        print("1.TO VIEW YOUR PROFILE\n2.TO MANAGE DELIVERIES \n3.DELIVERY HISTORY\n4.TO LOG OUT")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            emp_profile(emp_details)
        elif choice == 2:
            emp_deliveries(emp_details)
        elif choice == 3:
            emp_d_history()
        elif choice == 4:
            return
        else:
            print("Invalid choice")



def emp_profile(emp_details):
    print("YOUR DETAILS")
    print("YOUR ID:", emp_details[0])
    print("YOUR NAME:", emp_details[1])
    print("YOUR PHONE NUMBER:", emp_details[2])
    print("YOUR PASSWORD:", '*' * len(emp_details[3]))

    while True:
        print("1.TO CHANGE YOUR USER NAME\n2.TO CHANGE YOUR PHONE NUMBER\n3.TO CHANGE YOUR PASSWORD\n4.TO GO BACK")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("YOUR CURRENT USERNAME:", emp_details[1])
            new_username = input("ENTER YOUR NEW USERNAME: ")
            ch_emp_name(emp_details[0],new_username)
            print("USERNAME CHANGED SUCCESSFULLY")
        elif choice == 2:
            print("YOUR CURRENT PHONE NUMBER:", emp_details[2])
            new_phonenumber = input("ENTER YOUR NEW PHONE NUMBER: ")
            ch_emp_phno(emp_details[2], new_phonenumber)
            print("PHONE NUMBER CHANGED SUCCESSFULLY")
        elif choice == 3:
            while True:
                current_pass = input("ENTER YOUR CURRENT PASSWORD: ")
                ver = emp_verify_password(emp_details[0], current_pass)
                if ver:
                    new_password = input("ENTER YOUR NEW PASSWORD: ")
                    ch_emp_password(emp_details[0], new_password)
                    print("PASSWORD CHANGED SUCCESSFULLY")
                    break
                else:
                    print("PASSWORD INCORRECT TRY AGAIN")
                    break
        elif choice == 4:
            return
        else:
            print("Invalid choice")


def emp_deliveries(emp_details):
    print("#                          THE ORDERS TO BE DELIVERED                               #")
    d_s = view_deliveries(emp_details[0])
    for i in d_s:
        print(i)
    while True:
        print(" TYPE '1' TO PICK THE ORDER")
        print(" TYPE '2' TO DELIVER THE ORDER ")
        print(" TYPE '3' TO GO BACK ")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            d_id = input("ENTER THE ORDER-ID TO PICK: ")
            pick_order(d_id)
            print("ORDER PICKED SUCCESSFULLY")
        elif choice == 2:
            print("YOUR ORDERS IN TRANSIT: ")
            o_id = in_transit(emp_details[0])
            print(o_id)
            o_details=order_details(o_id[0][0])
            print(o_details)
            print(" ")
            d_id = int(input("ENTER THE ORDER-ID TO DELIVER: "))
            deliver_order(d_id)
            print("ORDER DELIVERED SUCCESSFULLY")
        elif choice == 3:
            break
        else:
            print("Invalid choice")



def emp_d_history():
    pass