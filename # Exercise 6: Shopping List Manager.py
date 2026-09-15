# Exercise 6: Shopping List Manager

shopping_list = []


def add_item():
    item = input("Item to add: ").strip()
    if item == "":
        print("Item cannot be empty.")
    else:
        shopping_list.append(item)
        print(f"{item} added.")


def remove_item():
    item = input("Item to remove: ").strip()
    if item in shopping_list:
        shopping_list.remove(item)
        print(f"{item} removed.")
    else:
        print(f"{item} is not on the list.")


def view_list():
    if not shopping_list:
        print("Your list is empty.")
    else:
        print("Your list:")
        for i in range(len(shopping_list)):
            print(f" {i + 1}. {shopping_list[i]}")


def count_items():
    print(f"You have {len(shopping_list)} item(s) on your list.")


def sort_list():
    shopping_list.sort()
    print("List sorted alphabetically.")


while True:
    print("\n--- SHOPPING LIST ---")
    print("1. Add item")
    print("2. Remove item")
    print("3. View list")
    print("4. Count items")
    print("5. Sort list (bonus)")
    print("6. Quit")

    choice = input("Choose: ").strip()

    if choice == "1":
        add_item()
    elif choice == "2":
        remove_item()
    elif choice == "3":
        view_list()
    elif choice == "4":
        count_items()
    elif choice == "5":
        sort_list()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Please choose a valid option (1-6).")