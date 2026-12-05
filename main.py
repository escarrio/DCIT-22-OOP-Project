from phone import phone

Phone_1 = phone("Iphone 14", "Pro", "Space Gray", "128GB", "16GB", False)
Phone_2 = phone("Asus Rog 9", "Pro", "Gray", "128GB", "16GB", False)
Phone_3 = phone("Samsung A24", "Ultra", "Black", "128GB", "16GB", False)

phones = [Phone_1, Phone_2, Phone_3]

Phone_1.call()
Phone_2.sell()          
Phone_3.sell()

print(Phone_1.brand)
print(Phone_1.model)
print(Phone_1.color)
print(Phone_1.storage)
print(Phone_1.Ram)
print(Phone_1.for_sale)