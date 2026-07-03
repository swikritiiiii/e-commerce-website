#Step 1: opening the file in reading mode
file = open("shop.txt.txt", 'r')
f = file.readlines()[1:] #skips header
products = []
for line in f:
    p = line.split(',')
    if len(p) == 5:
        name = p[0]
        brand = p[1]
        quantity = int(p[2])
        cost_price = float(p[3])
        origin = p[4]

        #creating dictionary:
        product = {"name" : name, "brand" : brand, "quantity" : quantity, "cost_price" : cost_price, "origin" : origin}

        #adding product to products
        products.append(product)

file.close()
#Step 2 : show product
def show_products(products):
    print(" " * 80)
    print("Dear customer, Welcome to WeCare Skin Care Store.")
    print(" " * 80)
    print(" " * 80)
    print("Product" + " " * 15+ "Brand" + " " * 10 + "Quantity" + " " * 8 + "Price" + " " * 12 + "Country")
    print("-" * 80)

    for p in products:
        selling_price = p['cost_price']*2
        print("{: <20} {: <15} {: <15} Rs.{: <15.2f} {}".format(p['name'], p['brand'], p['quantity'], selling_price, p['origin']))

#calling the function
show_products(products)
