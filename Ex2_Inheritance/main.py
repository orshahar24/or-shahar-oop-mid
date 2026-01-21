from security import Stock, Bond, Option



def get_valid_number(prompt, min_val=0, max_val=float('inf')):
    
    while True:
        try:
            val = float(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"Value must be between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_valid_text(prompt):
    while True:
        text = input(prompt)
        if text.replace(" ", "").isalpha():
            return text
        print("Invalid input. Use letters only.")

def get_base_data():
    name = input("Symbol/Name: ")
    price = get_valid_number("Price: ")
    amount = int(get_valid_number("Quantity: ")) 
    return name, price, amount



def main():
    
    
    print("\n--- Create Stock ---")
    name, price, amount = get_base_data() 
    sector = get_valid_text("Sector: ")  
    
    stock = Stock(name, price, amount, sector)
    print(f"Result: {stock.name} Dividend = {stock.calc_dividend(5):.2f}")


   
    print("\n--- Create Bond ---")
    name, price, amount = get_base_data()
    interest = get_valid_number("Interest % (0-100): ", 0, 100) 
    
    bond = Bond(name, price, amount, interest)
    print(f"Result: Annual Coupon = {bond.calc_annual_coupon():.2f}")


    
    print("\n--- Create Option ---")
    name, price, amount = get_base_data()
    strike = get_valid_number("Strike Price: ")
    
    opt = Option(name, price, amount, strike)
    print(f"Result: Is Profitable at 150? {opt.check_profitability(150)}")

if __name__ == "__main__":
    main()