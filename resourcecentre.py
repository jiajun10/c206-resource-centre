# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

cameras = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]
laptops = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


def menu():
    choice = -1
    # valid choices are 0 to 4 (0 = Quit)
    while not MENU_MIN <= choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("0. Quit")
        choice = int(input("Enter your choice >"))
        if not MENU_MIN <= choice <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return choice


def go():
    choice = menu()
    while choice != MENU_MIN:

        if choice == 1:
            print("")
            print("==============================================")
            print("Add an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == TYPE_CAMERA:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                cameras.append([tag, desc, AVAILABLE, ""])
                print("Digital camera added.")
            elif item_type == TYPE_LAPTOP:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                laptops.append([tag, desc, AVAILABLE, ""])
                print("Laptop added.")
            else:
                print("Invalid item type.")

        elif choice == 2:
            print("")
            print("==============================================")
            print("Display available items")
            print("==============================================")
            for item in cameras:
                if item[2] == AVAILABLE:
                    print(item[0], item[1])
            for item in laptops:
                if item[2] == AVAILABLE:
                    print(item[0], item[1])

        elif choice == 3:
            print("")
            print("==============================================")
            print("Loan an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == TYPE_CAMERA:
                for item in cameras:
                    if item[2] == AVAILABLE:
                        print(item[0], item[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for item in cameras:
                    if item[0] == tag:
                        if item[2] == AVAILABLE:
                            item[2] = LOANED
                            item[3] = due_date
                            print("Camera", tag, "loaned out.")
            elif item_type == TYPE_LAPTOP:
                for item in laptops:
                    if item[2] == AVAILABLE:
                        print(item[0], item[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for item in laptops:
                    if item[0] == tag:
                        if item[2] == AVAILABLE:
                            item[2] = LOANED
                            item[3] = due_date
                            print("Laptop", tag, "loaned out.")
            else:
                print("Invalid item type.")

        elif choice == 4:
            print("")
            print("==============================================")
            print("Return an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == TYPE_CAMERA:
                tag = input("Enter asset tag >")
                for item in cameras:
                    if item[0] == tag:
                        item[2] = AVAILABLE
                        item[3] = ""
                        print("Camera", tag, "returned.")
            elif item_type == TYPE_LAPTOP:
                tag = input("Enter asset tag >")
                for item in laptops:
                    if item[0] == tag:
                        item[2] = AVAILABLE
                        item[3] = ""
                        print("Laptop", tag, "returned.")
            else:
                print("Invalid item type.")

        else:
            print("Invalid choice.")

        choice = menu()

    print("Good bye.")


def tag_unused():
    return "___never___"


go()