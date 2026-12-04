# FPL21: Missing-Value Cleaning

*Note: The uploaded `cleaned_data.csv` file was generated using Sample 1.*

## Sample 1: Multiple Categories with Missing Values
**Input:**
```text
6
Electronics 100
Books 200
Electronics NA
Books 300
Clothing NA
Clothing 450
```
**Output:**
```text
Missing Values Filled: 2
Category Averages:
Books: 250.00
Clothing: 450.00
Electronics: 100.00
```

## Sample 2: No Missing Values
**Input:**
```text
5
Grocery 120
Dairy 80
Grocery 150
Bakery 60
Dairy 90
```
**Output:**
```text
Missing Values Filled: 0
Category Averages:
Bakery: 60.00
Dairy: 85.00
Grocery: 135.00
```

## Sample 3: Decimal Values and Multiple NAs in Same Category
**Input:**
```text
7
Hardware 40.5
Software NA
Hardware NA
Hardware 59.5
Software 120.0
Software NA
Software 150.0
```
**Output:**
```text
Missing Values Filled: 3
Category Averages:
Hardware: 50.00
Software: 135.00
```
