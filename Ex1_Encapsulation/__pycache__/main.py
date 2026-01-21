from invoice import Invoice

def main():
    name = input("Name: ")

    
    while True:
        inv_id = input("ID: ")
        if len(inv_id) == 9 and inv_id.isdigit():
            break
        print("Invalid ID (must be 9 digits)") 

    
    while True:
        city = input("City: ")
        if city.replace(" ", "").isalpha():
            break
        print("Invalid City (letters only)")

    try:
        amount = float(input("Amount: "))
        tax = float(input("Tax: "))
        
        inv = Invoice(name, inv_id, amount, tax, city)
        inv.show()

    except ValueError:
        print("Amount/Tax must be numbers")

if __name__ == "__main__":
    main()