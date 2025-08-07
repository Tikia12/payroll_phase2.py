def input_employee_data():
    first_name = input("Enter first name:")
    last_name = input("Enter last name:")
    from_date = input("Enter from date  (MM/DD/YYYY):")
    to_date = input("Enter to date (MM/DD/YYYY):")
    while True:
            try:
                hours_worked = float(input("Enter total hours worked:"))
                if hours_worked < 0:
                    raise ValueError 
                    break
            except ValueError: 
                print("Please enter a valid number greater than 0.")
    while True:
            try:
                 income_tax_rate = float(input("Enter income tax rate (as a decimal, e.g., 0.15):")) 
                 if income_tax_rate < 0 or income_tax_rate > 1:
                      raise ValueError 
            except VauleError:
                 print("Please enter a valid tax rate between 0 nd 1.")           
    gross_pay = hours_worked * hourly_rate
    income_tax = gross_pay * income_tax_rate
    net_pay = gross_pay - income_tax 
    employee = {
         "name": f"{first_name} {last_name}",
         "from_date": from_date,
         "to_date": to_date,
         "hours_worked": hours_worked,
         "hourly_rate": hourly_rate,
         "income_tax_rate": income_tax_rate,
         "gross_pay": gross_pay,
         "income_tax": income_tax,
         "net_pay": net_pay 
    }    
    return employee 
def display_employee_info(employee):
    print("\n--- Employee Pay Info ---") 
    print(f"Name: {employee['name']}")
    print(f"From Date: {employee['from_date']}") 
    print(f"To Date: {employee['to_date']}")
    print(f"Total Hours Worked: {employee['hours_worked']}")
    print(f"Hourly Rate: ${employee['hourly_rate']:.2f}")
    print(f"Gross Pay: ${employee['gross_pay']:.2f}") 
    print(f"Income Tax: ${employee['income_tax']:.2f}")
    print(f"Net Pay: ${employee['net_pay']:.2f}")
def display_totals(totals):
    print("\n=== Cumulative Totals ===")
    print(f"Total Gross Pay: ${totals['gross_pay']:.2f}") 
    print(f"Total Income Tax: ${totals['income_tax']:.2f}")
    print(f"Total Net Pay: ${totals['net_pay']:.2f}") 
def main(): 
    employee = [] 
    totals = {
        "gross_pay": 0,
        "income_tax": 0,
        "net_pay": 0
    }
    while True:
        emp = input_employee_data()
        employee.append(emp)
        totals["gross-pay"] += emp["gross_pay"]
        totals["income_tax"] =+ emp["income_tax"] 
        totals["net_pay"] += emp["net_pay"]
        again = input("\nDo you want to enter another employee? (y/n):").lower() 
        if again != 'y':
           break 
        for emp in employee:
             display_employee_info(emp)
        display_totals(totals)
        if __name__ == "__main__": 
            main()      