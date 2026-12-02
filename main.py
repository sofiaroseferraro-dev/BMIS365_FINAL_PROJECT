# Big Sky Boards - Ingredient and Pre-Order Manager
# BMIS 365 Final Project - Sofia Ferraro
# Run this file to start the app.

import inventory
import boards
import reports
import simulation


# Displays the main menu
def show_menu():
    print("\n=== Big Sky Boards: Ingredient and Pre-Order Manager ===")
    print("1. View ingredients")
    print("2. Add or restock an ingredient")
    print("3. View suppliers")
    print("4. View board menu")
    print("5. Record a pre-order")
    print("6. Show expired and low-stock alerts")
    print("7. Remove expired items")
    print("8. Pre-order report")
    print("9. Charts")
    print("10. Run brie reorder simulation")
    print("11. Save and exit")


# Load ingredients, orders, and the waste log from their CSV files
ingredients = inventory.load_ingredients()
orders = boards.load_orders()
waste = inventory.load_waste()

running = True

# Main menu loop - runs until the user chooses 11 (Save and exit)
while running:
    show_menu()
    choice = input("Choose an option (1-11): ").strip()

    if choice == "1":
        inventory.view_ingredients(ingredients)
    elif choice == "2":
        inventory.add_ingredient(ingredients)
    elif choice == "3":
        inventory.view_suppliers()
    elif choice == "4":
        boards.show_boards(ingredients)
    elif choice == "5":
        boards.record_order(ingredients, orders)
    elif choice == "6":
        inventory.show_alerts(ingredients)
    elif choice == "7":
        inventory.remove_expired(ingredients, waste)
    elif choice == "8":
        reports.show_report(orders, waste, ingredients)
    elif choice == "9":
        reports.show_charts(orders, ingredients)
    elif choice == "10":
        simulation.run_simulation()
    elif choice == "11":
        inventory.save_ingredients(ingredients)
        boards.save_orders(orders)
        inventory.save_waste(waste)
        print("Saved ingredients.csv, orders.csv, and waste.csv. Goodbye!")
        running = False
    else:
        print("That is not a menu option. Please enter a number from 1 to 11.")
