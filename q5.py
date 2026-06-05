def check_discount(total_price, ticket_quantity, coupon_code):
    if coupon_code == "nontonseru" and ticket_quantity >= 2:
        total_price -= 15000
    return total_price
total_price = 100000
ticket_quantity = 3
coupon_code = "nontonseru"
final_price = check_discount(total_price, ticket_quantity, coupon_code)
print(f"The final price after discount is: {final_price}")