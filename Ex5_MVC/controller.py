from model import Model
from view import View

class Controller:
    def __init__(self):
        self.model = Model()
        self.view = View()

    def run(self):
        while True:
            choice = self.view.show_menu()

            if choice == '1':
                n, a, p = self.view.get_person_details()
                self.model.add_person(n, a, p)
                print("Person added successfully!")

            elif choice == '2':
                all_people = self.model.get_all_people()
                self.view.display_list(all_people)

            elif choice == '3':
                print("Goodbye!")
                break
            
            else:
                print("Invalid option, please try again.")