
def is_multiple(n1, n2):
    
    if n1 == 0 or n2 == 0:
        return False
    
    return (n1 % n2 == 0) or (n2 % n1 == 0)

def main():
    print("--- Multiples Finder (REPL) ---")
    print("Enter -1 at any time to exit.\n")

    
    while True:
        try:
            
            input_str = input("Enter first number: ")
            val1 = int(input_str)
            
           
            if val1 == -1:
                print("Exiting program. Goodbye!")
                break

            input_str2 = input("Enter second number: ")
            val2 = int(input_str2)
            
            if val2 == -1:
                print("Exiting program. Goodbye!")
                break

            result = is_multiple(val1, val2)

            if result:
                print(f"Yes! One is a multiple of the other ({val1}, {val2}).")
            else:
                print(f"No relation found between {val1} and {val2}.")
            
            print("-" * 20) 

        except ValueError:
            print("Error: Please enter valid integers only.")

if __name__ == "__main__":
    main()