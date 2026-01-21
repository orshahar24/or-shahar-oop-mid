class Security:
    def __init__(self, name, price, amount):
        self.name = name
        self.price = price if price > 0 else 0
        self.amount = amount if amount >= 0 else 0

    def get_market_value(self):
        return self.price * self.amount


class Stock(Security):
    def __init__(self, name, price, amount, sector):
        super().__init__(name, price, amount) 
        self.sector = sector

    
    @property
    def sector(self):
        return self._sector

    @sector.setter
    def sector(self, value):
        if value.replace(" ", "").isalpha():
            self._sector = value
        else:
            raise ValueError("Sector must contain letters only")

    def calc_dividend(self, percent):
        return self.get_market_value() * (percent / 100)


class Bond(Security):
    def __init__(self, name, price, amount, interest):
        super().__init__(name, price, amount)
        self.interest = interest

    @property
    def interest(self):
        return self._interest
    
    @interest.setter
    def interest(self, value):
        if 0 <= value <= 100:
            self._interest = value
        else:
            raise ValueError("Interest must be between 0 and 100")

    def calc_annual_coupon(self):
        return self.get_market_value() * (self.interest / 100)


class Option(Security):
    def __init__(self, name, price, amount, strike_price):
        super().__init__(name, price, amount)
        self.strike_price = strike_price

    @property
    def strike_price(self):
        return self._strike_price
    
    @strike_price.setter
    def strike_price(self, value):
        self._strike_price = value if value > 0 else 0

    def check_profitability(self, current_market_price):
        return current_market_price > self.strike_price