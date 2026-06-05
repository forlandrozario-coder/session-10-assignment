def calculate_split_bill(total_bill, number_of_people, tip_percentage):
    tip_amount = (tip_percentage / 100) * total_bill
    total_amount = total_bill + tip_amount
    amount_per_person = total_amount / number_of_people
    return amount_per_person
total_bill = 100000
number_of_people = 4
tip_percentage = 10
amount_per_person = calculate_split_bill(total_bill, number_of_people, tip_percentage)
print(f"Each person should pay: {amount_per_person}")
