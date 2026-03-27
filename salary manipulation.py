'''Problem Statement: Salary Calculation and Increment Analysis

In an organization, two employees—one senior (older) and one junior (younger)—receive salary increments based on different policies. The management has decided to revise their salaries by adding a fixed bonus along with a percentage-based increment.

The senior employee receives a fixed bonus of 50 units along with an increment equal to 5 times their current salary.
The junior employee receives a fixed bonus of 30 units along with an increment equal to 3 times their current salary.

Your task is to write a Python program that:

Takes the current salaries of both employees as input.
Calculates the new salary for each employee based on the given rules.
Displays the updated salary of the junior employee.
Displays the updated salary of the senior employee.
Displays the total combined salary after the increment'''
oldersalary=int(input())
youngersalary=int(input())
newsalaryofolderonr=50+(oldersalary*5)
newsalaryofyoungone=30+(youngersalary*3)
print(newsalaryofyoungone)
print(newsalaryofolderonr)
print(newsalaryofolderonr+newsalaryofyoungone)
