class Invoice:
    def __init__(self, name, inv_id, amount, tax, city):
        self.name = name
        self.tax = tax
        # Setters triggers
        self.inv_id = inv_id      
        self.amount = amount      
        self.city = city          

    @property
    def inv_id(self):
        return self._inv_id

    @inv_id.setter
    def inv_id(self, value):
        if len(value) == 9 and value.isdigit():
            self._inv_id = value
        else:
            raise ValueError("ID must be 9 digits")

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        if value.replace(" ", "").isalpha(): 
            self._city = value
        else:
            raise ValueError("City must be letters only")

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value if value >= 0 else 0

    def calc_final(self):
        return self._amount * (1 + self.tax / 100)

    def show(self):
        
        print(f"Name: {self.name}")
        print(f"ID: {self.inv_id}")
        print(f"City: {self.city}")
        print(f"Total: {self.calc_final():.2f}")