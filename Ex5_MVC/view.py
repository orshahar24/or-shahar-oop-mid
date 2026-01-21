class View:
    def show_menu(self):
        print("\n--- Main Menu ---")
        print("1. Add Person")
        print("2. Show All People")
        print("3. Exit")
        return input("Choose option (1-3): ")

    def get_person_details(self):
        print("\n--- Enter Details ---")
        name = input("Name: ")
        address = input("Address: ")
        
        # --- כאן הוספנו את בדיקת התקינות ---
        while True:
            phone = input("Phone (10 digits): ")
            
            # בדיקה: האם זה רק מספרים? והאם האורך הוא 10?
            if phone.isdigit() and len(phone) == 10:
                break  # אם תקין - צא מהלולאה
            
            print("Invalid phone number! Must be exactly 10 digits. Try again.")
        # -------------------------------------
        
        return name, address, phone

    def show_message(self, message):
        print(message)

    def show_list(self, people_list):
        print("\n--- List of People ---")
        if not people_list:
            print("The list is empty.")
        else:
            for person in people_list:
                print(person)