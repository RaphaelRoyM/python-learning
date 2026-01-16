import random
import string
def generate_password(length):
  characters=string.ascii_letters+string.digits+'_'+'@'
  password=''.join(random.choice(characters) for _ in range (length))
  return password

password_size=int(input('enter size of password that you need to generate :'))
print('generated password: ',generate_password(password_size))