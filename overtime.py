name = input("Enter the name:")
wage = int(input("Enter the wage:"))
hours = int(input("Enter the hours:"))

Hourly_wage = wage*hours
Overtime_amount = 1.5*Hourly_wage

print("Name:",name)
print("Wage:",wage)
print("Hours:",hours)
print("Refular hourly wage:",Hourly_wage)
print("Toatal overtime amount:",Overtime_amount)