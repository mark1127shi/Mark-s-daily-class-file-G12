import string
print(string.ascii_letters)
print(string.punctuation)#all special character
mylist = [2,3,5,100,200]
print(min(mylist)+max(mylist))# get the max and min num
#sum()
#string module
#binary(based on 2)  decimal(based on 10)
#transistor in CPU
#check password

def check(p):
     if len(p) < 10:
          return False

     has_letter = any(c in string.ascii_letters for c in p)
     has_digit = any(c in string.digits for c in p)
     has_symbol = any(c in string.punctuation for c in p)
     return has_letter and has_digit and has_symbol
for _ in range(5):
    p = str(input())
    if check(p) == True:
        print('your password is safe')
        break
    elif check(p) == False:
        print('your password is unsafe, try again')
else:
    print('you input too many unsafe passwords')
import random


psw = ''
random.shuffle(psw)
print(psw)
import string
def generate_password():
    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits
    specials = string.punctuation
    password = [
        random.choice(upper),
        random.choice(lower),
        random.choice(digits),
        random.choice(specials)
    ]
    all_chars = upper + lower + digits + specials
    for _ in range(6):
        password.append(random.choice(all_chars))
        random.shuffle(password)
    return "".join(password)
print("Generated password:", generate_password())
