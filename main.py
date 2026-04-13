# Функция считает количество каждой буквы в слове
def count_letters(word):
    letter_count = {}
    for i in word:
        if i in letter_count:
            letter_count[i] += 1
        else:
            letter_count[i] = 1

    return letter_count


# Функция находит самую частую букву
def find_max_letter(letter_count):
    max_letter = ""
    max_count = 0

    for i, c in letter_count.items():
        if c > max_count:
            max_letter = i
            max_count = c

    print(f"Самая повторяющаяся буква в слове: '{max_letter}' встречается {max_count} раз")


# Основная программа
# Проверка корректрного ввода слова
while True:
    word = input("Введите слово\n").upper()
    if word == "" or not word.isalpha():
        print("Некорректный ввод")
    else:
        break;

count = count_letters(word)
find_max_letter(count)