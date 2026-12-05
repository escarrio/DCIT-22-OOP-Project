#DeJesus

class Phone:
    def __init__(self, brand, model, color, storage, ram, for_sale):
        self.brand = brand
        self.model = model
        self.color = color
        self.storage = storage
        self.ram = ram
        self.for_sale = for_sale
        self.is_on = True

    def display_info(self):
        print(f"Brand    : {self.brand}")
        print(f"Model    : {self.model}")
        print(f"Color    : {self.color}")
        print(f"Storage  : {self.storage}")
        print(f"RAM      : {self.ram}")
        print(f"for_sale : {self.for_sale}")

    def call(self):
        print(f"You are making a call using the {self.brand} {self.model}.")

    def sell(self):
        if self.for_sale:
            self.for_sale = False
            print(f"The {self.brand} {self.model} has been sold!")
        else:
            print(f"The {self.brand} {self.model} is not for sale.")

    def turn_on(self):
        print(f"The {self.brand} {self.model} is turning on.")

    def turn_off(self):
        print(f"The {self.brand} {self.model} is turning off.")




