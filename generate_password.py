import random

digits = '0123456789'
lowercase_letters =  'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_.'
ambiguous = 'il1Lo0O'
questions = [
    ('Добавить в пароль цифры (0-9)? YES or NO', digits),
    ('Добавить в пароль буквы (a-z)? YES or NO', lowercase_letters),
    ('Добавить в пароль большие буквы (A-Z)? YES or NO', uppercase_letters),
    ('Добавить в пароль символы (!#$%&*+-=?@^_.)? YES or NO', punctuation),
    ('Использовать неоднозначные символы (il1Lo0O)? YES or NO', ambiguous)
]

def check_int():
    while True:
        num = input()
        if num.isdigit():
            num = int(num)
            return num
        else:
            print('Введите целое число.')

def check_answer():
    while True:
        answer = input()
        if answer.lower() == 'yes':
            return True
        elif answer.lower() == 'no':
            return False
        else:
            print('Введите корректный ответ')

def generate_password(length,chars):
    if len(chars) > length:
        length = len(chars)
        print('Длины пароля не хватает для выбранного числа категорий. Увеличили длину пароля до числа выбранных категорий')
    all_ch = ''.join(chars)
    needed = [random.choice(category) for category in chars]
    len_rest = length - len(needed)
    rest = [random.choice(all_ch) for i in range(len_rest)]
    password = needed + rest
    random.shuffle(password)

    return ''.join(password)

def get_info():
    print('Привет, я генератор паролей! Помогу тебе придумать надежный пароль')
    print('Сколько паролей тебе нужно?')
    n = check_int()
    print('Какая длина пароля нужна?')
    pass_len = check_int()
    chars = []
    for text, charset in questions:
        print(text)
        if check_answer():
            chars.append(charset)
    if len(chars) == 0:
        print('Выбраны все категории символов для составления паролей')
        chars = [digits, lowercase_letters, uppercase_letters, punctuation]
    return n, pass_len, chars
            
ch = list()
count_pass, len_pass, ch = get_info()
passwords = []
for _ in range(count_pass):
    passwords.append(generate_password(len_pass, ch))

print(*passwords)
