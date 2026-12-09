from mypackage.digital import add_digital
from mypackage.digital import get_digi
from mypackage.hr import get_hr,add_hr
from mypackage.tech import get_tech,add_tech


while True:

    print("\nPlease Select your Option..")
    print("1. Digital Manipulation")
    print("2. Hr Manipulation")
    print("3. Tech Manipulation")
    print("4. Exit")
    choice = int(input("Enter your Choice: "))
    if choice == 1:
        while True:
            print("\nYou Selected Digital Manipulation")
            print("1. Digital Staff List")
            print("2. Add Digital Employee")
            print("3. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                print(get_digi())
            elif choice == 2:
                print(add_digital())
            elif choice == 3:
                print("Thanks for Visiting..")
                break
            else:
                print("Invalid Option Try Again")
            
    elif choice == 2:
        while True:
            print("\nYou Selected Hr Manipulation..")
            print("1. Hr Staff List")
            print("2. Add Hr Employee")
            print("3. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                print(get_hr())
            elif choice == 2:
                print(add_hr())
            elif choice == 3:
                print("Thanks for Visiting..")
                break
            else:
                print("Invalid Option Try Again")

    elif choice == 3:
        while True:
            print("\nYou Selected Tech Manipulation..")
            print("1. Tech Staff List")
            print("2. Add Tech Employee")
            print("3. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                print(get_tech())
            elif choice == 2:
                print(add_tech())
            elif choice == 3:
                print("Thanks for Visiting..")
                break
            else:
                print("Invalid Option Try Again")
    elif choice == 4:
        print("Thanks for Using Tunez")
    else:
        print("Invalid option Please Try Again..")
   