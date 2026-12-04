# FPL24: Sales & Category Report

*Note: The uploaded `category_report.csv` and `category_sales.png` files were generated using **Sample 1**.*

## Sample 1: Multi-Category Sales Report
**Input:**
```text
5
Laptop Electronics 2 50000
Chair Furniture 4 3000
Notebook Stationery 10 120
Desk Furniture 1 15000
Headphones Electronics 3 2500
```
**Output:**
```text
Total Revenue: 135700.00
Top Product: Laptop
Category Revenue:
Electronics: 107500.00
Furniture: 27000.00
Stationery: 1200.00
```

## Sample 2: Repeated Product Names Across Transactions
**Input:**
```text
6
Mouse Electronics 5 600
Keyboard Electronics 2 1500
Mouse Electronics 4 600
Lamp Home 3 800
Keyboard Electronics 1 1500
Rug Home 2 1200
```
**Output:**
```text
Total Revenue: 14700.00
Top Product: Mouse
Category Revenue:
Electronics: 9900.00
Home: 4800.00
```

## Sample 3: Tie in Top Product Revenue
**Input:**
```text
4
Monitor Electronics 2 12000
Sofa Furniture 1 24000
Printer Electronics 3 4000
Lamp Furniture 4 1500
```
**Output:**
```text
Total Revenue: 66000.00
Top Product: Monitor, Sofa
Category Revenue:
Electronics: 36000.00
Furniture: 30000.00
```
