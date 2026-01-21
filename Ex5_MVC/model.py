from person import Person

class Model:
    def __init__(self):
        self.people = [] 

    def add_person(self, name, address, phone):
        new_p = Person(name, address, phone)
        self.people.append(new_p)

    def get_all_people(self):
        return self.people