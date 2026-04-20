import random 
import string 

allLowercase = string.ascii_lowercase
allUppercase = string.ascii_uppercase
allDigits = string.digits
allSymbols = string.punctuation

length = int(input("Length: "))
uppercase = input("Uppercase(y or n): ")
numbers = input("Numbers(y or n): ")
symbols = input("Symbols: ")

passwordChars = allLowercase

if(uppercase == "y"):
    passwordChars += allUppercase
if(numbers == "y"):
    passwordChars += allDigits
if(symbols == "y"):
    passwordChars += allSymbols

finalPassword = "".join(random.choices(passwordChars,k=length))


print(finalPassword)