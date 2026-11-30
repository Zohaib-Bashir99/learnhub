from secrets import choice
import string

Alphabets = string.ascii_letters+string.digits
Alphabets = ''.join([i for i in Alphabets if i not in ['0','1','L','I','O','l','o']])
CODE_LENGTH = 8
def generate_join_code():
    return ''.join([ choice(Alphabets) for _ in range(CODE_LENGTH)])
