product_cart = [100, 200, 300, 400, 500]

def total(cart_list):
    total = 0
    for value in cart_list:
   
        total += value
    return total



def average(total_value, length):
   
    return total_value / length




# Calculate total using the total function
total_value = total(product_cart)

# Calculate average using the average function
average_value = average(total_value, len(product_cart))

print(f"The total is {total_value} and the average is {average_value}")




