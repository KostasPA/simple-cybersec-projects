

enORdecode = input("Encode or decode?(1 or 2) ")

message = input("Your message please: ")

numbertoShift = int(input("Please give the number to shift "))
chars = []
final_message = ""

if(enORdecode == "1"):
    print("Encoding...")
    # you will write the encoding processE
    for c in message:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            new_char = chr((ord(c) - base+ numbertoShift) % 26 + base)
            # chars.append(new_char)
        else:
            new_char = c # spaces,numbers, symbols unchanged
        chars.append(new_char)           
else:
    print("Decoding....")
    for c in message:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            new_char = chr((ord(c) - base - numbertoShift) % 26 + base)
        else:
            new_char = c
        chars.append(new_char)
    # you will write the decoding processD

new_message = "".join(chars)


print(new_message)