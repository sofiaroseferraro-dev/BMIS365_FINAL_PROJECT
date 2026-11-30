# Big Sky Boards - Ingredient and Board Manager
# BMIS 365 Final Project - Sofia Ferraro

import inventory
import boards
import reports
import simulation


# Prints all the menu options.
def show_menu():
    print("\n--- Big Sky Boards Menu ---")
    print("1. View ingredients")
    print("2. Add or restock an ingredient")
    print("3. View suppliers")
    print("4. View board menu")
    print("5. Record a pre-order")
    print("6. Show expiring and low-stock alerts")
    print("7. Remove expired items")
    print("8. Pre-order report")
    print("9. Charts")
    print("10. Run 30-day simulation")
    print("11. Save and exit")


# Load saved data when the program starts.
ingredients = inventory.load_ingredients()
orders = boards.load_orders()

# Menu options that are not built yet.
coming_soon = ["3", "4", "6", "7"]
running = True

# Shows the menu and runs the user's choice until they pick Save and exit.
while running:
    show_menu()
    choice = input("Choose an option (1-11): ")

    if choice == "1":
        inventory.view_ingredients(ingredients)
    elif choice == "2":
        inventory.add_ingredient(ingredients)
    elif choice == "5":
        boards.record_order(ingredients, orders)
    elif choice == "8":
        reports.show_report(orders)
    elif choice == "9":
        reports.show_charts(orders)
    elif choice == "10":
        simulation.run_simulation()
    elif choice in coming_soon:
        print("Coming soon!")
    elif choice == "11":
        inventory.save_ingredients(ingredients)
        boards.save_orders(orders)
        print("Data saved. Goodbye!")
        running = False
    else:
        print("Menu option not available. Please enter a number from 1 to 11.")
