#Escario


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

class Android(Phone):
    def open_app(self):
        print("You've open Facebook app.")

class Iphone(Phone):
    def open_app(self):
        print("You've open Instagram app.")

android = Android("RealMe", "C65", "Yellow", "65GB", "8GB", True)
iphone = Iphone("Iphone14", "Pro", "Space Gray", "128GB", "16GB", False)

print(f"{android.brand} {android.model} {android.color} {android.storage} {android.ram} {android.for_sale}")
print(f"{iphone.brand} {iphone.model} {iphone.color} {iphone.storage} {iphone.ram} {iphone.for_sale}")

android.open_app()
iphone.open_app()