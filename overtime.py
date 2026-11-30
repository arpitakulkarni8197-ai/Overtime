name = input("Enter the name:")
age = int(input("Enter the age:"))
wage = int(input("Enter the wage:"))
hours = int(input("Enter the hours:"))
year = int(input("Enter the years:"))

Hourly_wage = wage*hours
Overtime_amount = 1.5*Hourly_wage
Bonus = year*Hourly_wage

print("Name:",name)
print("Age:",age)
print("Wage:",wage)
print("Hours:",hours)
print("Refular hourly wage:",Hourly_wage)
print("Toatal overtime amount:",Overtime_amount)
print("Bonus:",Bonus)
