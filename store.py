from catalog import catalog

cart = []



def print_header(text):
    print("\n\n\n")
    print("--------------------")
    print(text)
    print("--------------------")

def print_menu():
        print("Menu")
        print("1.-view Catalog")
        print("2.-Search Product")
        print("3.-View Cart")
        print("4.-Checkout")
        print("5.-Clear Cart")
        # more options here
        print("")
        print(" Q.- Quit")

def print_catalog():
    print_header("- Our Catalog -")
    for prod in catalog:
        #print(str(prod["id"]) + " " + prod["title"] + " $" + str(prod["price"]))
        print(f"| {prod['id']} | {prod['title'].ljust(15)} |  ${prod['price']} |")

    answer = input("Enter product ID or N to go back: ")  
    if answer == "n" or answer == "N":
        return  
    add_prouct_to_cart(answer)



def add_prouct_to_cart(prod_id):
     
     found = False
     
     for prod in catalog:
         if str(prod["id"]) == prod_id:
             found = True
             cart.append(prod)
             print(f"{prod["title"]} added to your cart.")

     if not found:
         print("** Error: product not found")



def search_product():
    text = input("Search text: ")
    found = False
    for prod in catalog: # checking each product
        if text in (str(prod["title"])): # if search text is in the product title
            found = True
            print(f"Found: ID {prod["id"]} | {prod["title"]} | ${prod["price"]}")
            choice = input("Do you want to add it to your cart? Y/N: ")
            if choice == "y":
                add_prouct_to_cart(prod["id"])

    if not found:
        print("** No products found")



        
def view_cart():
    print_header("Your Cart")
    if not cart:
        print("** Your cart is empty")
    else:
        for prod in cart:
            print(f"| {prod['id']} | {prod['title'].ljust(15)} |  ${prod['price']} |")
       
# function total
def total_cart():
        total = 0
        for prod in cart:
            total += prod("price")
        print(f"Total: ${total}")
        

# Create function for checkout
# # name email,phone number

def checkout():
    if not cart:
        print("** Your cart is empty")
        return
    print_header("Checkout")

    name = input("Enter your name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone number: ")
    total_cart()
    print("Thank you for your purchase!")

        # create new function to clear cart
        
    
def clear_cart():
        cart.clear()
        print("Cart cleared.")

# Add produuct to catalog
# ask user for id,title,price
# build dictionary to calalog
# add dictionary to catalog 
# add to menu
# add to main loop
def add_product_to_catalog():
        try:
            prod_id = int(input("Enter product ID: "))
            title = input("Enter product title: ")
            price = float(input("Enter product price: "))
            new_prod = {
                "id": prod_id,
                "title": title,
                "price": price
            }
            catalog.append(new_prod)
            print(f"{title} added to catalog.")

        except ValueError:
                print("** Error: invalid input")
                
    

### intialize store inventory
option = ""

while option != "q" and option != "Q":

    print_header("Welcome to Store xy")
    print_menu()

    option=input("choose an option: ")
    #print("user selected: " + option)

    if option == "1":
        print_catalog()
    elif option == "2":
        search_product()
    elif option == "3":
        view_cart()
        total_cart()
    elif option == "4":
        checkout()
    elif option == "5":
        clear_cart()
        

    elif option == "q" or option == "Q":
        print("bye!")
    else:
        print("** Error: invalid option")
    



