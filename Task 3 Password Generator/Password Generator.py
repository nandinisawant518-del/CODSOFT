import random
import string
length=int(input("Enter Password length:"))
characters=string.ascii_letters+string.digits+string.punctuation
Password=""
for i in range(length):
    Password+=random.choice(characters)
print("Generated Password:",Password)