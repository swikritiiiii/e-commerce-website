from read import products
from write import write_products, generate_invoice
from operations import show_products, buy_product, restock_product, apply_offer

def main():
    while True:
        #shows the main menu]
        print("WeCare Skin Care Sale System")
        print("1. Show Products")
        print("2. Buy Product")
        print("3. Restock Product")
        print("4. Exit")
        choice = input("Enter your choice: ")

        #shows all the product
        if choice == '1':
            show_products(products)

        #buying a product
        elif choice == '2':
            #stores all the bought items
            multiple_products = []
            while True:
                #ask for a valid alphabetic product name
                while True:
                    name = input ("Enter product name: ")
                    if any(char.isalpha() for char in name) and not any(char.isdigit() for char in name):
                        break
                    else:
                        print("Invalid input! Please enter alphabetic characters only. \n")
                #ask for quantity and handle input
                try:
                    quantity = int(input("Enter quantity: "))
                    if quantity <= 0:
                        print("Invalid input! Quantity must be a positive number. \n")
                        continue
                    #buy product
                    items = buy_product(products, name, quantity)
                    if items:
                        #add bought items to the list
                        multiple_products.extend(items)

                except ValueError:
                    print("Invalid quantity!")
                #ask user if they want to add more product
                choice = input ("Is there any other product you would like to add? (yes/no): \n").lower()
                if choice == 'no':
                    break
            #update file and generate invoice
            if multiple_products:
                write_products(products)
                generate_invoice(multiple_products, "sale")
                print("Invoice generated for all purchased items.\n")
            else:
                print("No items purchased.\n")

        #restocking product
        elif choice == '3':
            #store the restocked items
            restock_items = []
            while True:
                #ask for a valid alphabetic product name
                while True:
                    name = input("Enter product name: ")
                    if any(char.isalpha() for char in name) and not any(char.isdigit() for char in name):
                        break
                    else:
                        print("Invalid input! Please enter alphabetic characters only.\n")
                #ask for restock quantity
                try:
                    quantity = int(input("Enter restock quantity: "))
                    if quantity <= 0:
                        print("Invalid input! Quantity must be a positive number. \n")
                        continue
                    #restock the product
                    result = restock_product(products, name, quantity)
                    restock_items.extend(result)
                except ValueError:
                    print("Invalid quantity!")
                #ask user if they want to restock more product
                more = input("Is there any other product you would like to restock? (yes/no): ").lower()
                if more == 'no':
                    break
            #update file and generate invoice
            if restock_items:
                write_products(products)
                generate_invoice(restock_items, "restock")
                print("Invoice generated for all restocked items.\n")
            else:
                print("No items restocked.\n")

        #existing the system
        elif choice == '4':
            print("Existing the system. Thank you for choosing WeCare.")
            break

        #handle invalid choice
        else:
            print("Invalid choice. \n")

#run the main() function only if the file is being run directly
if __name__ == "__main__":
    main()
