from functools import reduce

employees = [
    {'name': 'Anu', 'salary': 30000, 'experience': 2},
    {'name': 'Ravi', 'salary': 50000, 'experience': 5},
    {'name': 'Meera', 'salary': 40000, 'experience': 3},
    {'name': 'John', 'salary': 25000, 'experience': 1}
]

# # Give every employee a 10% salary increase. Return the revised salaries in input order.

# def calculate_salary(employees):
#     return round(employees['salary'] + employees['salary'] * 0.10)

# revised_salary = list(map(calculate_salary, employees))
# print(revised_salary)

# # Select full employee records with at least 3 years of experience.

# def filter_emp(employees):
#     return employees['experience'] >= 3 

# emp_list = list(filter(filter_emp, employees))

# print("emp_list", emp_list)

# # Sort employees by salary from lowest to highest.

# def sort_emp(employees):
#     return employees['salary']

# salary_revise = sorted(employees, key=sort_emp, reverse=True)
# print(salary_revise)

# # Calculate the total monthly salary before increments.
# def calculate_total(previous, employees):
#     return previous + employees['salary']

# total_income = reduce(calculate_total, employees, 0)
# print(total_income)

# Find employees earning at least 40000 and return only their names.
def find_emp(employees):
    return employees['salary'] >= 40000

def getnames(emplist):
    return emplist['name']
    
find_emps = list(map(getnames, filter(find_emp, employees)))
print(find_emps)