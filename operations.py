from read import products, show_products

#apply buy 3 get 1 free
def apply_offer(quantity):
    free_items = quantity // 4
    paid_quantity = quantity - free_items
    return paid_quantity, free_items

#check for the product and apply offer
def buy_product(products, product_name, quantity):
    bought_items = []
    for p in products:
        #case insensitive
        if p['name'].lower() == product_name.lower():
            free_items = quantity // 3
            #chceks for avaibility of product
            total_items = quantity + free_items
            if p['quantity'] >= total_items:
                p['quantity'] -= total_items
                #add total bought quantity with free
                bought_items.append({"name": p['name'], "quantity": quantity + free_items, "cost_price": p['cost_price']})
                print("Added" + str(quantity) + " + " + str(free_items) + " (free) " + p['name'] + " to cart. \n")
#bought items are updated in the txt file
                return bought_items
            else:
                print("Not enough stock! \n")
    #return empty list if error
    return []
#restocking the products
def restock_product(products, product_name, quantity):
    restocked_items = []
    for p in products:
        #case insensitive
        if p['name'].lower() == product_name.lower():
            p['quantity'] += quantity
            print("Restocked" + str(quantity) + " units of " + product_name + ". \n")
            return [{"name": p['name'], "quantity": quantity, "cost_price": p['cost_price']}]

    print("Product not found. \n")
    #return empty list if error
    return [] 
