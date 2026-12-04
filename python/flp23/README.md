# FPL23: Student Performance Analytics

*Note: The uploaded `student_report.csv` file was generated using **Sample 1**.*

## Sample 1: Mixed Pass/Fail (Subject Failure & Attendance Failure)
**Input:**
```text
5
Aarav 85 90 95 88
Rohan 35 80 75 90
Diya 70 75 80 72
Meera 60 65 70 75
Kabir 40 40 40 80
```
**Output:**
```text
Student Averages:
Aarav: 90.00 (Pass)
Rohan: 63.33 (Fail)
Diya: 75.00 (Fail)
Meera: 65.00 (Pass)
Kabir: 40.00 (Pass)
Class Average: 66.67
Topper: Aarav
Pass Count: 3
Failing Students: Rohan, Diya
```

## Sample 2: Topper Tie and Low Attendance Failure
**Input:**
```text
4
Ananya 85 90 95 92
Vikram 95 85 90 84
Neha 75 80 85 70
Dev 50 55 60 78
```
**Output:**
```text
Student Averages:
Ananya: 90.00 (Pass)
Vikram: 90.00 (Pass)
Neha: 80.00 (Fail)
Dev: 55.00 (Pass)
Class Average: 78.75
Topper: Ananya, Vikram
Pass Count: 3
Failing Students: Neha
```

## Sample 3: All Students Pass (No Failing Students)
**Input:**
```text
3
Isha 72 78 84 85
Karan 60 66 72 76
Zoya 90 92 94 95
```
**Output:**
```text
Student Averages:
Isha: 78.00 (Pass)
Karan: 66.00 (Pass)
Zoya: 92.00 (Pass)
Class Average: 78.67
Topper: Zoya
Pass Count: 3
Failing Students: None
```
