import datetime
from read import products
from operations import apply_offer

#writes the list of product to the file
def write_products(products, filename="shop.txt.txt"):
    with open(filename, 'w') as file:
        file.write("Name,Brand,Quantity,Cost Price,Origin\n")
        for p in products:
            file.write (p['name'] + "," + p['brand'] + "," + str(p['quantity']) + "," + str(p['cost_price']) + "," + p['origin'] + "\n")

#generating invoice for sale and restock
def generate_invoice(items, invoice_type="sale"):
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    filename = "{}_invoice_{}.txt".format(invoice_type, timestamp)

    with open(filename, 'w') as file:
        file.write(invoice_type.upper() + " INVOICE\n")
        file.write("-" * 100 + "\n")
        total = 0 #total invoice amount

        for item in items:
            name = item['name']
            quantity = item['quantity']

            if invoice_type == "sale":
                price = item['cost_price'] * 2
                #apply buy 3 get 1 free 
                paid_quantity, free_items = apply_offer(quantity)
                subtotal = paid_quantity * price
                file.write(name + " x" + str(quantity) + " (Pay for " + str(paid_quantity) + ", " + str(free_items) + " Free) at Rs." + str(round(price, 2)) + " = Rs." + str(round(subtotal, 2)) + "\n")

            else:
                #calculate price for sales and restock
                price = item['cost_price']
                subtotal = quantity * price
                file.write(name + " x" + str(quantity) + " at Rs." + str(round(price, 2)) + " = Rs." + str(round(subtotal, 2)) + "\n")
            total += subtotal
            
        file.write("-" * 100 + "\nTotal = Rs." + str(round(total, 2)) + "\n")
        
#return invoice filename
    return filename

#calling functions
write_products(products)
