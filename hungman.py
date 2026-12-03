import random
word_list =  ['КЛЮЧ', 'КНИГА', 'ЕНОТ', 'МАШИНКА', 'КОРОВА', 'ТЕЛЕЖКА', 'ШЛЕМ', 'КНОПКА', 'ШНУР', 'ЧЕРНЫЙ', 
'ВЛАСТЕЛИН', 'СКАЙП', 'ДУБ', 'ЧАСЫ', 'ТРУБА', 'ЕЛКА', 'ИНСТИТУТ', 'КОРОБКА', 'ТАБЛИЧКА', 'ВОДА', 'СКОВОРОДА', 
'МНОГОНОЖКА', 'ЕВРЕЙ', 'ТЕРМИТ', 'КАЧОК', 'РУЛОН', 'МАГНИТОФОН', 'НОГА', 'СЛОН', 'МИКРОВОЛНОВКА', 'ТОРТ', 'МАК', 
'ДЫМ', 'ЧАЙКА', 'ВАЛЕТ', 'ПЛИНТУС', 'ШАПКА', 'ДИНОЗАВР', 'ТОРШЕР', 'БАЛАЛАЙКА', 'БАНКА', 'ЯХТА', 'ОВЦА', 'БАНАН', 
'ДУБ', 'АНИМЕ', 'РАДУГА', 'БУКВА', 'ВЕЛОСИПЕД', 'БАНДЖО', 'ГОЛУБЬ', 'ВИНТОВКА', 'КУБОК', 'ЖАСМИН', 'ТЕЛЕФОН', 
'АНДРОИД', 'ГОРА', 'ХАЛАТ', 'ЖЕТОН', 'ОБОД', 'МЫЛО', 'ЙОГ', 'ШИШКА', 'ДОЛЛАР', 'КОЛОНКА', 'КУБИК', 'ОМАР', 
'РАКЕТА', 'МОРКОВКА', 'ЗЕРКАЛО', 'МОЛОТ', 'ВОЗДУХ', 'ЗМЕЙ', 'ЁЖ', 'ПАЛЬМА', 'МАСЛО', 'ДИДЖЕЙ', 'МЕШОК', 'ТЮБИК', 
'МОЗГ', 'ПОЕЗД', 'РОЗЕТКА', 'ПАРАШЮТИСТ', 'БЕЛКА', 'ШПРОТЫ', 'САМОСВАЛ', 'ПАЗЛ', 'БУТЫЛКА', 'КРЕМЛЬ', 'ПИЦЦА', 
'МАКАРОНЫ', 'КОВЕР', 'ЗУБЫ', 'ЯРЛЫК', 'КАШАЛОТ', 'МАРС', 'ШАКАЛ', 'ПОМАДА', 'ДЖИП', 'ЛЕЩ', 'КАМЕНЬ', 'ДИСК']

def get_word():
    return random.choice(word_list).upper()

# функция получения текущего состояния
def display_hangman(tries):
    stages = [  # финальное состояние: голова, торс, обе руки, обе ноги
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                ''',
                # голова, торс, обе руки, одна нога
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                ''',
                # голова, торс, обе руки
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                ''',
                # голова, торс и одна рука
                '''
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                ''',
                # голова и торс
                '''
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                ''',
                # голова
                '''
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                ''',
                # начальное состояние
                '''
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                '''
    ]
    return stages[tries]

def print_word(word, letters):
    for i in word:
        if i in letters:
            print(i,end ='')
        else:
            print('_',end='')
    print()

def play(word):
    word_completion = '_' * len(word)  # строка, содержащая символы _ на каждую букву задуманного слова
    guessed = False                    # сигнальная метка
    guessed_letters = []               # список уже названных букв
    guessed_words = []                 # список уже названных слов
    tries = 6                          # количество попыток
    print('Давайте играть в угадайку слов!')
    print(display_hangman(tries))
    print(word_completion)
    while True:
        word_try = input('Введите букву или слово : ').upper()
        if not word_try.isalpha():
            print('Попробуйте еще раз!')
        if word_try in guessed_words:
            print('Вы уже называли это слово. Попробуйте ещё раз с новым вариантом!')
            print(f'Осталось попыток {tries}')
        if len(word_try) > 1:
            if word_try == word:
                print(f'Поздравляем! Вы угадали слово {word}')
                break
            else:
                if word_try not in guessed_words:
                    guessed_words.append(word_try)
                    tries -= 1
                    print(f'Неверно. Попробуйте еще раз! Осталось попыток {tries}')
                    print(display_hangman(tries))
                    print_word(word, guessed_letters)
                    if tries == 0:
                        print(f'Вы не смогли угадать слово: {word}')
                        break
        if word_try in word:
            if word_try not in guessed_letters:
                guessed_letters.append(word_try)
                print('Вы угадали букву')
                print_word(word,guessed_letters)
                if all(letter in guessed_letters for letter in word):
                    print(f'Поздравляем! Вы угадали слово {word}')
                    guessed = True
                    break
            else:
                print('Вы уже называли эту букву. Попробуйте ещё раз с новым вариантом!')
                print(f'Осталось попыток {tries}')
        else:
            if word_try in guessed_letters:
                 print('Вы уже называли эту букву. Попробуйте ещё раз с новым вариантом!')
                 print(f'Осталось попыток {tries}')
            else:
                guessed_letters.append(word_try)
                tries -= 1
                print(display_hangman(tries))
                print(f'Неверно. Попробуйте еще раз! осталось попыток {tries}')
                print(display_hangman(tries))
                print_word(word, guessed_letters)
                if tries == 0:
                    print(f'Вы не смогли угадать слово: {word}')
                    break

play(get_word().upper())
while True:
    ans = input('Продолжаем игру? Да или Нет : ').lower()
    if ans == 'нет':
        print('Спасибо за игру! До встречи!')
        break
    elif ans == 'да':
        print('Давайте продолжим!')
        play(get_word().upper())
    else:
        print('Введите корректный ответ')

            


