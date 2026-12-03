# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 4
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


def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")


def menu():
    choice = -1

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


def choose_item_type():
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    return int(input("Enter option to select item type >"))


def add_item():
    print_header("Add an item")
    item_type = choose_item_type()

    if item_type == TYPE_CAMERA:
        asset_tag = input("Enter asset tag >")
        description = input("Enter description >")
        cameras.append([asset_tag, description, AVAILABLE, ""])
        print("Digital camera added.")
    elif item_type == TYPE_LAPTOP:
        asset_tag = input("Enter asset tag >")
        description = input("Enter description >")
        laptops.append([asset_tag, description, AVAILABLE, ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")


def display_items():
    print_header("Display available items")

    for camera in cameras:
        if camera[2] == AVAILABLE:
            print(camera[0], camera[1])

    for laptop in laptops:
        if laptop[2] == AVAILABLE:
            print(laptop[0], laptop[1])


def loan_item():
    print_header("Loan an item")
    item_type = choose_item_type()

    if item_type == TYPE_CAMERA:
        for camera in cameras:
            if camera[2] == AVAILABLE:
                print(camera[0], camera[1])

        asset_tag = input("Enter asset tag >")
        due_date = input("Enter due date >")

        for camera in cameras:
            if camera[0] == asset_tag:
                if camera[2] == AVAILABLE:
                    camera[2] = LOANED
                    camera[3] = due_date
                    print("Camera", asset_tag, "loaned out.")

    elif item_type == TYPE_LAPTOP:
        for laptop in laptops:
            if laptop[2] == AVAILABLE:
                print(laptop[0], laptop[1])

        asset_tag = input("Enter asset tag >")
        due_date = input("Enter due date >")

        for laptop in laptops:
            if laptop[0] == asset_tag:
                if laptop[2] == AVAILABLE:
                    laptop[2] = LOANED
                    laptop[3] = due_date
                    print("Laptop", asset_tag, "loaned out.")

    else:
        print("Invalid item type.")


def return_item():
    print_header("Return an item")
    item_type = choose_item_type()

    if item_type == TYPE_CAMERA:
        asset_tag = input("Enter asset tag >")

        for camera in cameras:
            if camera[0] == asset_tag:
                camera[2] = AVAILABLE
                camera[3] = ""
                print("Camera", asset_tag, "returned.")

    elif item_type == TYPE_LAPTOP:
        asset_tag = input("Enter asset tag >")

        for laptop in laptops:
            if laptop[0] == asset_tag:
                laptop[2] = AVAILABLE
                laptop[3] = ""
                print("Laptop", asset_tag, "returned.")

    else:
        print("Invalid item type.")


def go():
    choice = menu()
    while choice != MENU_MIN:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        else:
            print("Invalid choice.")

        choice = menu()

    print("Good bye.")


go()