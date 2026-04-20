


user_password = input("Δωσε password: ")

count = 0;

if len(user_password) >= 8:
    count += 1
else:
    print("Your password should be over 8 characters🙂")

if sum(1 for c in user_password if c.isupper()) >= 2:
    count += 1
if sum(1 for c in user_password if c.islower()) >= 2:
    count += 1
if sum(1 for c in user_password if c.isdigit()) >= 1:
    count += 1
if sum(1 for c in user_password if not c.isalnum()) >= 1:
    count += 1

if count <= 2:
    print("Your password is weak")
elif count <= 4:
    print("You can do better!")
else:
    print("Strong")

print(f"Score: {count}/5")