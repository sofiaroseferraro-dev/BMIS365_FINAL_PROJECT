# Big Sky Boards Ingredient and Board Manager
 
## Business Problem
Big Sky Boards is a small catering business that makes fresh, low-priced
charcuterie boards for events. The owner does not track expiration dates on
her meats, cheeses, and fruit, so she throws out spoiled product and often
restocks too late, which delays customer orders. This app tracks ingredients,
their expiration dates, and pre-orders in one place.
 
## Business Question
At what stock level should we reorder each ingredient so we rarely throw out
expired product or delay an order?
 
## How to Run
1. Open the project folder in VS Code
2. Install matplotlib once: `py -m pip install matplotlib`
3. Run `main.py`
4. Choose an option from the menu
## Menu Options
1. View ingredients
2. Add or restock an ingredient
3. View suppliers (coming soon)
4. View board menu (coming soon)
5. Record a pre-order
6. Show expiring and low-stock alerts (coming soon)
7. Remove expired items (coming soon)
8. Pre-order report
9. Charts
10. Run 30-day simulation
11. Save and exit
## Files
- `main.py` - runs the menu
- `inventory.py` - loads, saves, shows, and updates ingredients
- `boards.py` - board recipes and pre-orders
- `reports.py` - groups the orders, prints the pre-order report, and draws the charts
- `simulation.py` - simulates a month of brie orders to test reorder levels
- `ingredients.csv` - ingredient cost, quantity, expiration date, and reorder level
- `orders.csv` - pre-orders that have been recorded
- `ingredient_usage.png` - bar chart of how much of each ingredient the orders used
- `boards_by_date.png` - line chart of boards due for pickup on each date
- `simulation_results.png` - line chart of simulation results for each reorder level
## Charts
 
![Ingredients used by pre-orders](ingredient_usage.png)
 
Crackers and grapes are used in the largest amounts, so they need the highest
reorder levels; prosciutto is used least and can be ordered in smaller batches.
 
![Boards due for pickup by date](boards_by_date.png)
 
Saturdays are the busiest pickup days every week, so ingredients should be
restocked by Thursday to be ready for the weekend rush.
 
## Simulation
 
**Question:** At what stock level should we reorder brie so we rarely throw out
expired product or delay an order?
 
**How it works:** Each day, a random number of pre-orders (0 to 5) come in, and
each one is a random board (basic, medium, or deluxe), which uses 2, 4, or 6 oz
of brie. When brie falls to the reorder level, 48 oz is ordered from Clark Fork
Dairy and arrives 2 days later. Each delivery expires 7 days after it arrives,
and the oldest brie is used first. I simulated 1,000 months for reorder levels
of 10, 20, 30, 40, and 50 oz and counted delayed orders (not enough brie) and
ounces of brie thrown out because they expired.
 
![Simulation results](simulation_results.png)
 
**Recommendation:** Reorder brie when stock falls to 40 oz. That is the lowest
level with fewer than 1 delayed order a month (about 0.3), and it wastes about
33 oz (about $25) a month. Reordering at 30 oz saves about $10 a month in waste
but delays about 1 order a month. Since a late board for an event can lose a
customer, the extra $10 is worth it. Going to 50 oz almost never delays an
order but wastes about $38 a month.
 
**Assumption:** Every day is equally busy. In real life, Saturdays are the
busiest pickup days (see the pickup date chart), so the owner may need a higher
reorder level before weekends.
 
## Author
Sofia Ferraro
 