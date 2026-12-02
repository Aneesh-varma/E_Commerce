from REPOSITORIES.managers import *

def manager_portal(man_details):
    print("WELCOME MANAGER,", man_details[1])

    while True:
        print("TYPE '1' TO VIEW YOUR PROFILE")
        print("TYPE '2' TO MANAGE THE PRODUCTS")
        print("TYPE '3' TO MANAGE THE DELIVERY")
        print("TYPE '4' TO LOG OUT")

        m_choice = input("ENTER YOUR CHOICE: ")
        if m_choice == "1":
            man_profile(man_details)
        elif m_choice == "2":
            product_management()
        elif m_choice == "3":
            delivery_management(man_details[0])
        elif m_choice == "4":
            return



def man_profile(man_details):
    print("YOUR DETAILS")
    print("YOUR ID:", man_details[0])
    print("YOUR NAME:", man_details[1])
    print("YOUR PHONE NUMBER:", man_details[2])
    print("YOUR PASSWORD:", '*' * len(man_details[3]))

    while True:
        print("1.TO CHANGE YOUR USER NAME\n2.TO CHANGE YOUR PHONE NUMBER\n3.TO CHANGE YOUR PASSWORD\n4.TO GO BACK")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("YOUR CURRENT USERNAME:", man_details[1])
            new_username = input("ENTER YOUR NEW USERNAME: ")
            ch_man_name(man_details[0], new_username)
            print("USERNAME CHANGED SUCCESSFULLY")
        elif choice == 2:
            print("YOUR CURRENT PHONE NUMBER:", man_details[2])
            new_phonenumber = input("ENTER YOUR NEW PHONE NUMBER: ")
            ch_man_phno(man_details[2], new_phonenumber)
            print("PHONE NUMBER CHANGED SUCCESSFULLY")
        elif choice == 3:
            while True:
                current_pass = input("ENTER YOUR CURRENT PASSWORD: ")
                ver = man_verify_password(man_details[0], current_pass)
                if ver:
                    new_password = input("ENTER YOUR NEW PASSWORD: ")
                    ch_man_password(man_details[0], new_password)
                    print("PASSWORD CHANGED SUCCESSFULLY")
                    break
                else:
                    print("PASSWORD INCORRECT TRY AGAIN")
                    break
        elif choice == 4:
            return
        else:
            print("Invalid choice")



def product_management():
    while True:
        print("1.TO MANAGE ELECTRONICS\n2.TO MANAGE FASHION\n3.TO MANAGE KITCHEN/HOME APPLIANCES\n4.TO GO BACK")
        cat_choice = int(input("ENTER YOUR CHOICE: "))
        if cat_choice == 1:
            electronics_management()
        elif cat_choice == 2:
            fashion_management()
        elif cat_choice == 3:
            kitchen_management()
        elif cat_choice == 4:
            break
        else:
            print("INVALID CHOICE")


def delivery_management(man_id):
    print(" ")
    print(" WELCOME TO DELIVERY MANAGEMENT ")
    while True:
        print("1. TYPE '1' TO ASSIGN THE DELIVERY")
        print("2. TYPE '2' TO SEE THE ORDER STATUS")
        print("3. TYPE '3' TO GO BACK ")
        m_choice = input("ENTER YOUR CHOICE: ")

        if m_choice == "1":
            print("#                           ORDERS TO BE ASSIGNED                             #")
            orders = orders_view()
            if orders:
                for i in orders:
                    print("ORDER ID: ", i[0])
                    print("CUSTOMER ID: ", i[1])
                    print("CUSTOMER NAME: ", i[2])
                    print("CUSTOMER PH-NO: ", i[3])
                    print("CUSTOMER ADDRESS: ", i[4])
                    print("PRODUCT NAME: ", i[5])
                    print('PRODUCT PRICE: ', i[6])
                    print("PRODUCT DESCRIPTION: ", i[7])
                    print("PRODUCT QUANTITY: ", i[8])
                    print("PRODUCT STATUS: ", i[9])
                    print(" ")

                    assign_id = input('ENTER THE ID TO ASSIGN THE ORDER: ')
                    order_assignment(assign_id, man_id)
            else:
                print("NO ORDERS FOUND")

        elif m_choice == "2":
            o_status=order_status(man_id)
            for i in o_status:
                print(i)
        elif m_choice == "3":
            break
        else:
            print("INVALID CHOICE")

