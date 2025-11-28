import random

chars = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

password_length = int(input("Parolanız kaç karakter olsun? "))

generated_password = ""

for i in range(password_length):
    generated_password += random.choice(chars)

print("Oluşturulan parola:", generated_password)
