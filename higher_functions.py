# БЛОК 1
# 1
# list comprehensions
list_num = [1, 2, 3, 4, 5, 6]
even_list = [i for i in list_num if i % 2 == 0]
print(even_list)

# filer()
list_num_2 = [1, 2, 3, 4, 5, 6]
even_list_2 = filter(lambda x: x % 2 == 0, list_num_2)
print(list(even_list_2))


# 2
# list comprehensions
letter_list = ["hello", "python", "home", "work"]
new_list_four = [i for i in letter_list if len(i) > 4]
print(new_list_four)

# filer()
letter_list_2 = ["hello", "python", "home", "work"]
new_list_four_2 = filter(lambda x: len(x) > 4, letter_list_2)
print(list(new_list_four_2))


# 3
# list comprehensions
list_num_two = [-84, 0, -2, -43, 35, 100, -100]
positive_numbers = [i for i in list_num_two if i >= 0]
print(positive_numbers)

# filer()
list_num_two_2 = [-84, 0, -2, -43, 35, 100, -100]
positive_numbers_2 = filter(lambda x: x >= 0, list_num_two_2)
print(list(positive_numbers_2))


# 4
# list comprehensions
title_lines = ["apple", "Banana", "Cat"]
new_title_lines = [i for i in title_lines if i == i.capitalize()]
print(new_title_lines)

# filer()
title_lines_2 = ["apple", "Banana", "Cat"]
new_title_lines_2 = filter(lambda x: x.capitalize() == x, title_lines_2)
print(list(new_title_lines_2))


# 5
# list comprehensions
list_mail = ["ivan@gmail.com", "ergergeg@mail.ru", "roman234@gmail.com", ]
new_list_gmail = [i for i in list_mail if "gmail.com" in i]
print(new_list_gmail)

# filer()
list_mail_2 = ["ivan@gmail.com", "ergergeg@mail.ru", "roman234@gmail.com", ]
new_list_gmail_2 = filter(lambda x: x.endswith("@gmail.com"), list_mail_2)
print(list(new_list_gmail_2))


# 6
# list comprehensions
list_palidrom = ["lamal", "mam", "hulk", "car"]
new_dict_palidrom = [i for i in list_palidrom if i[:] == i[::-1]]
print(new_dict_palidrom)

# filer()
list_palidrom_2 = ["lamal", "mam", "hulk", "car"]
new_dict_palidrom_2 = filter(lambda x: x[::-1] == x, list_palidrom_2)
print(list(new_dict_palidrom_2))


# 7
# list comprehensions
empty_string = ["", "big", " ", "car"]
line_text = [i for i in empty_string if i.strip()]
print(line_text)

# filer()
empty_string_2 = ["", "big", " ", "car"]
line_text_2 = filter(lambda x: x.strip(), empty_string_2)
print(list(line_text_2))

print()


# БЛОК 2
# 1
# list comprehensions
squares_numbers = [1, 2, 3, 4]
new_squares = [i ** 2 for i in squares_numbers]
print(new_squares)

# map()
squares_numbers_2 = [1, 2, 3, 4]
new_squares_2 = map(lambda x: x ** 2, squares_numbers_2)
print(list(new_squares_2))


# 2
# list comprehensions
name_animals = ["cat", "dog"]
upper_string = [i.upper() for i in name_animals]
print(upper_string)

# map()
name_animals_2 = ["cat", "dog"]
upper_string_2 = map(lambda x: x.upper(), name_animals_2)
print(list(upper_string_2))


# 3
# list comprehensions
string_numbers = ["1", "2", "3"]
transformation_int = [int(i) for i in string_numbers]
print(transformation_int)

# map()
string_numbers_2 = ["1", "2", "3"]
transformation_int_2 = map(lambda x: int(x), string_numbers_2)
print(list(transformation_int_2))


# 4
# list comprehensions
name_list = ["John", "Alex"]
new_name_list = ["Mr." + i for i in name_list]
print(new_name_list)

# map()
name_list_2 = ["John", "Alex"]
new_name_list_2 = map(lambda x: "Mr." + x, name_list_2)
print(list(new_name_list_2))


# 5
# list comprehensions
fruits_list = ["apple", "pear"]
len_letter_list = [len(i) for i in fruits_list]
print(len_letter_list)

# map()
fruits_list_2 = ["apple", "pear"]
len_letter_list_2 = map(lambda x: len(x), fruits_list_2)
print(list(len_letter_list_2))


# 6
# list comprehensions
number_list = [3.1415, 2.718, 1.618]
list_rounding = [round(i, 2) for i in number_list]
print(list_rounding)

# map()
number_list_2 = [3.1415, 2.718, 1.618]
list_rounding_2 = map(lambda x: round(x, 2), number_list_2)
print(list(list_rounding_2))


# 7
# list comprehensions
list_dates = ["2025-10-17", "2023-03-01"]
new_format = [i[:-3]for i in list_dates]
print(new_format)

# map()
list_dates_2 = ["2025-10-17", "2023-03-01"]
new_format_2 = map(lambda x: x[:-3], list_dates_2)
print(list(new_format_2))

print("Hello World!")
