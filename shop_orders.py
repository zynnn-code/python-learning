# --- CARDS ---
# clean(text): give back text stripped and lowercase
def clean(text):
    text = text.strip().lower()
    return text
# apply_discount(price, percent): give back price minus the percent
def apply_discount(price,percentage):
    discounted_price = price - price * percentage / 100
    return discounted_price

# ask_quantity(): loop: ask "Quantity: "
def ask_quantity():
    while True:
        try:
            qty = int(input("Quantity: "))

 #     less than 1 → "Quantity must be at least 1", ask again
            if qty < 1:
                print("Quantity must be at least 1")

#     good → return it
            else:
                return qty
            
#     not a whole number → "Please type a whole number", ask again
        except ValueError:
            print("Please type a whole number")

# --- SET UP ---
# 1. products dict: dress 25.00, top 12.50, jeans 30.00, scarf 8.00
products = {"dress": 25.00, "top": 12.50, "jeans": 30.00, "scarf": 8.00}

# 2. order_total = 0
order_total = 0

# --- TAKING THE ORDER ---
# 3. loop forever:
while True:

# 3a. ask "Product (or done to finish): " and clean it
        item = clean(input("Product (or done to finish): "))
# 3b. if done → stop the loop
        if item == "done":
            break
# 3c. if sold → qty = ask_quantity()
        if item in products:
            qty = ask_quantity()

#               write the product to orders.txt ("a"), qty times
            with open ("orders.txt","a") as f:
                for i in range(qty):
                    f.write(f"{item}\n")

#               add price × qty to order_total
            order_total = order_total + products[item] * qty

#               print "Added 2 x dress - £50.00"
            print(f"Added {qty} x {item} - £{products[item]*qty:.2f}")

# 3d. otherwise → print "Sorry, we don't sell hat"
        else:
            print(f"Sorry, we don't sell {item}")


# --- AFTER THE LOOP ---
# 4. print Order total
print(f"Order total: £{order_total:.2f}")
#    if order_total is 50 or more → print Discount (10%) and To pay (use apply_discount)
if order_total >= 50:
    to_pay = apply_discount(order_total,10)
    print(f"Discount (10%): -£{order_total-to_pay:.2f}")
   
#    otherwise → To pay is the full total
else:
    to_pay = order_total
print(f"To pay: £{to_pay:.2f}")
# 5. count = 0; open orders.txt ("r"); for each line: strip, if it's a product → count + 1
count = 0
try:
    with open("orders.txt","r") as f:
        for line in f:
            name = line.strip()
            if name in products:            
             count = count + 1
            
#    no file → count stays 0
except FileNotFoundError:
        pass
#    print "All-time items sold: N"
print(f"All-time items sold: {count}")