# inventory.py
# Ingredient data, supplier info, the waste log, and the input checks used across the app

# Allowed units for ingredient quantities
UNITS = ["slices", "oz", "pieces"]

# Supplier info for menu option 3 (read-only)
suppliers = {
    "Mountain Meats Co.": {"sells": "salami and prosciutto", "open": "Mon-Fri", "delivery_days": 3},
    "Clark Fork Dairy": {"sells": "brie", "open": "Mon-Sat", "delivery_days": 2},
    "Bitterroot Produce": {"sells": "grapes", "open": "Every day", "delivery_days": 1},
    "Big Sky Bakery Supply": {"sells": "crackers", "open": "Mon-Fri", "delivery_days": 2}
}


# Reads ingredients.csv into a dictionary keyed by ingredient name.
# Numbers come in as text, so they are converted with float() and int().
def load_ingredients():
    ingredients = {}
    file = open("ingredients.csv", "r")
    file.readline()  # skip the header row
    for line in file:
        if line.strip() != "":  # skip blank lines
            parts = line.strip().split(",")
            ingredients[parts[0]] = {"cost": float(parts[1]), "qty": int(parts[2]), "unit": parts[3],
                                     "expires": parts[4], "reorder": int(parts[5])}
    file.close()
    return ingredients


# Saves the ingredients dictionary to ingredients.csv, one line per ingredient
def save_ingredients(ingredients):
    file = open("ingredients.csv", "w")
    file.write("item,cost,qty,unit,expires,reorder\n")
    for item in ingredients:
        details = ingredients[item]
        file.write(item + "," + str(details["cost"]) + "," + str(details["qty"]) + "," + details["unit"] +
                   "," + details["expires"] + "," + str(details["reorder"]) + "\n")
    file.close()


# Reads waste.csv into a list. Each entry is one batch that was thrown out.
def load_waste():
    waste = []
    file = open("waste.csv", "r")
    file.readline()  # skip the header row
    for line in file:
        if line.strip() != "":  # skip blank lines
            parts = line.strip().split(",")
            waste.append({"date": parts[0], "item": parts[1], "qty": int(parts[2]), "cost": float(parts[3])})
    file.close()
    return waste


# Saves the waste list to waste.csv
def save_waste(waste):
    file = open("waste.csv", "w")
    file.write("date,item,qty,cost\n")
    for entry in waste:
        file.write(entry["date"] + "," + entry["item"] + "," + str(entry["qty"]) + "," + str(entry["cost"]) + "\n")
    file.close()


# Keeps asking until the user enters a whole number from lowest to highest.
# isdigit() is checked first, so letters and negative numbers never reach int().
def get_whole_number(prompt, lowest, highest):
    valid = False
    while not valid:
        answer = input(prompt).strip()
        if answer.isdigit() and int(answer) >= lowest and int(answer) <= highest:
            valid = True
        else:
            print("Please enter a whole number from", lowest, "to", highest)
    return int(answer)


# Keeps asking until the user enters a price between $0.01 and $100.00.
# Splitting on "." lets a price like 0.75 through but rejects text like "free".
def get_price(prompt):
    valid = False
    while not valid:
        answer = input(prompt).strip()
        parts = answer.split(".")
        if len(parts) <= 2 and parts[0].isdigit() and parts[len(parts) - 1].isdigit():
            price = float(answer)
            if price >= 0.01 and price <= 100:
                valid = True
        if not valid:
            print("Please enter a price from 0.01 to 100.00, like 0.75")
    return round(price, 2)


# Keeps asking until the user enters a date as YYYY-MM-DD with a valid month and day.
# Every date in the app uses this format so dates can be compared as text.
def get_date(prompt):
    valid = False
    while not valid:
        answer = input(prompt).strip()
        parts = answer.split("-")
        if len(parts) == 3 and len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2:
            if parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit():
                month = int(parts[1])
                day = int(parts[2])
                if month >= 1 and month <= 12 and day >= 1 and day <= 31:
                    valid = True
        if not valid:
            print("Please enter the date as YYYY-MM-DD, like 2026-12-14")
    return answer


# Keeps asking until the user enters text that isn't blank.
# Commas aren't allowed because they would split the value into extra CSV columns.
def get_text(prompt):
    answer = input(prompt).strip()
    while answer == "" or "," in answer:
        print("This can't be blank or contain a comma.")
        answer = input(prompt).strip()
    return answer


# Option 1: lists each ingredient's stock, cost, expiration date, and reorder level.
# Flags anything at or below its reorder level.
def view_ingredients(ingredients):
    print("\n--- Ingredients ---")
    for item in ingredients:
        details = ingredients[item]
        status = ""
        if details["qty"] <= details["reorder"]:
            status = "  << LOW, reorder now"
        print(item.title() + ":", details["qty"], details["unit"], "| $" + str(details["cost"]), "each | expires",
              details["expires"], "| reorder at", str(details["reorder"]) + status)


# Option 2: restocks an existing ingredient or adds a new one.
# New names have to be confirmed so a typo doesn't create a fake ingredient.
def add_ingredient(ingredients):
    item = get_text("Ingredient name (for example, brie): ").lower()
    if item in ingredients:
        details = ingredients[item]
        amount = get_whole_number("How many " + details["unit"] + " to add (1-1000): ", 1, 1000)
        details["qty"] = details["qty"] + amount
        details["expires"] = get_date("Expiration date of the new stock (YYYY-MM-DD): ")
        print("Restocked " + item + ". You now have", details["qty"], details["unit"] + ".")
    else:
        confirm = input(item + " is not on the list. Add it as a new ingredient? (y/n): ").strip().lower()
        if confirm == "y":
            unit = input("Unit (slices, oz, or pieces): ").strip().lower()
            while unit not in UNITS:
                print("Please type slices, oz, or pieces.")
                unit = input("Unit (slices, oz, or pieces): ").strip().lower()
            cost = get_price("Cost per " + unit + " in dollars (for example, 0.75): ")
            qty = get_whole_number("Quantity in " + unit + " (1-1000): ", 1, 1000)
            expires = get_date("Expiration date (YYYY-MM-DD): ")
            reorder = get_whole_number("Reorder level in " + unit + " (0-1000): ", 0, 1000)
            ingredients[item] = {"cost": cost, "qty": qty, "unit": unit, "expires": expires, "reorder": reorder}
            print("Added " + item + ":", qty, unit + ".")
        else:
            print("Nothing was added.")


# Option 3: lists each supplier, what they sell, the days they're open, and delivery time
def view_suppliers():
    print("\n--- Suppliers ---")
    for name in suppliers:
        details = suppliers[name]
        print(name + ": sells", details["sells"], "| open", details["open"], "| delivery takes",
              details["delivery_days"], "day(s)")


# Option 6: checks every ingredient against today's date and its reorder level.
# YYYY-MM-DD dates compare correctly as text, so < means "before".
def show_alerts(ingredients):
    today = get_date("Today's date (YYYY-MM-DD): ")
    print("\n--- Alerts for", today, "---")
    alerts = 0
    for item in ingredients:
        details = ingredients[item]
        if details["qty"] > 0 and details["expires"] < today:
            print("EXPIRED:", item, "-", details["qty"], details["unit"], "expired on", details["expires"])
            alerts = alerts + 1
        elif details["qty"] > 0 and details["expires"] == today:
            print("EXPIRES TODAY:", item, "-", details["qty"], details["unit"])
            alerts = alerts + 1
        if details["qty"] <= details["reorder"]:
            print("LOW STOCK:", item, "-", details["qty"], details["unit"], "left, reorder at", details["reorder"])
            alerts = alerts + 1
    if alerts == 0:
        print("No alerts. Everything is fresh and stocked.")


# Option 7: sets expired ingredients to 0 and logs them in the waste list with their cost
def remove_expired(ingredients, waste):
    today = get_date("Today's date (YYYY-MM-DD): ")
    removed = 0
    for item in ingredients:
        details = ingredients[item]
        if details["qty"] > 0 and details["expires"] < today:
            cost = round(details["qty"] * details["cost"], 2)
            waste.append({"date": today, "item": item, "qty": details["qty"], "cost": cost})
            print("Removed", details["qty"], details["unit"], "of", item, "- waste cost $" + str(cost))
            details["qty"] = 0
            removed = removed + 1
    if removed == 0:
        print("Nothing has expired. No items were removed.")
    else:
        print(removed, "item(s) moved to the waste log. Restock them with option 2.")
