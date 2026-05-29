# 1
def union(text_1, text_2):
    return text_1 + text_2


print(union("Привет", "Python"))


# 2
def len_string(text):
    return len(text)


print(len_string("Функции"))


# 3
def numbers_lines(text, num):
    return text * num


print(numbers_lines("Строки", 3))


# 4
def sample_line(text):
    return text[0] + text[-1]


print(sample_line("Методы"))


# 5
def ret_index(text):
    return text[2:5]


print(ret_index("Возврат"))


# 6
def search_letter(text):  # через метод
    return text.count("а")


print(search_letter("Программирование"))


# 6.2
def search_letter_1(text):  # через перебор символов | for
    count = 0

    for i in text:
        if i == "а":
            count += 1

    return count

print(search_letter_1("Программирование"))


# 7
def replacement(text):  # через метод
    return text.replace(" ", "_")


print(replacement("  name  "))


# 7.2
def replacement_1(text):  # через перебор символов | for
    result = ""

    for i in text:
        if i == " ":
            result += "_"
        else:
            result += i

    return result


print(replacement_1("  name  "))


# 8
def reverse_string(text):
    return text[::-1]


print(reverse_string("reverse"))


# 9
def up_string(text):
    return text.upper()


print(up_string("Программа"))


# 10
def capital_string(text):
    return text.title()


print(capital_string("сервер"))


# 11
def del_space(text):
    return text.strip()


print(del_space("   Строки   "))


# 12
def palindrome(text):
    return text == text[::-1]


print(palindrome("lamal"))


# 13
def only_numbers(text):
    return text.isdigit()


print(only_numbers("Err0r"))


# 14
def only_letter(text):
    return text.isalpha()


print(only_numbers("404"))


# 15
def check_start(text):
    return text.startswith("Hello")


print(check_start("Hello World!"))


# 16
def return_list(text):
    return text.split()


print(return_list("Приветствую куратор"))


# 17
def concatenation_strings(text):
    return ", ".join(text)


print(concatenation_strings(["Все", "программисты", "это", "умеют!"]))


# 18
def user_inform(name, age):  # надеюсь не нужна проверка здесь на: "лет"/ "года"
    return f"Меня зовут {name}, мне {age} года"


print(user_inform("Рауф", 22))


# 19
def numbers_words(text):
    return len(text.split())


print(numbers_words("Все должны уметь программировать на python"))


# 20
def dictionary_letters(text):
    result = {}

    for i in text:
        if i in result:
            result[i] += 1
        else:
            result[i] = 1

    return result


print(dictionary_letters("мама"))


# 21
def longest_word(text):  # через метод
    return max(text.split(), key=len)


print(longest_word("Приветствую всех программистов"))




# 21.2
def longest_word_1(text):  # через перебор символов | for
    words = text.split()
    min_max = text[0]

    for i in words:
        if len(i) > len(min_max):
            min_max = i

    return min_max


print(longest_word_1("Приветствую всех программистов"))


# 22  плохо понял эту задачу, не понимаю библиотеки
import random
import string

def password_random(num):
    password = ""
    all_symbols = string.ascii_letters + string.digits + string.punctuation

    for i in range(num):
        char = random.choice(all_symbols)
        password += char

    return password


print(password_random(20))


