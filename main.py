import random
chars = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

password = int(input("Harf sayısını giriniz: "))
my_password = ""

for i in range(password):
    my_password += random.choice(chars)
    
print(my_password)
    
