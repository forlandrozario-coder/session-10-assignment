def calculaate_overtime_salary(base_salary,total_hourse_worked):
    if total_hourse_worked > 40:
        overtime_hourse = total_hourse_worked - 40
        overtime_pay = overtime_hourse * 50000
        return overtime_pay + base_salary
    else:
        return base_salary
base_salary = 500000
total_hourse_worked = 45
total_salary = calculaate_overtime_salary(base_salary,total_hourse_worked)
print(f"the total salary is {total_salary}")
       