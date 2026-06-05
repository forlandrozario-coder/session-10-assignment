def format_address(street, city, province, postal_code):
    formatted_string = f"street: {street}, city: {city}, {province}, ({postal_code})"
    return formatted_string
street = "123 Main St"                      
city = "Toronto"
province = "ON"
postal_code = "M5V 3L9"
formatted_address = format_address(street, city, province, postal_code)
print(formatted_address)