# 1
def sum_numbers(text):
    return sum(text)


print(sum_numbers([30, 20, 60]))


# 2
def max_min_numbers(text):
    return f"Максимальный элемент: {max(text)}. Минимальный элемент: {min(text)}"


print(max_min_numbers([15, 74, 32]))


# 3
def average_number(text):
    return sum(text) / len(text)


print(average_number([10, 60, 20]))


# 4
def list_len(text):
    return len(text)


print(list_len([20, 30, 40, 50]))


# 5
def reverse_list(text):
    return text[::-1]


print(reverse_list([20, 30, 40, 55]))


# 6
def del_repeat(text):
    pass


# 7
def unification_list(text1, text2):
    return text1 + text2


print(unification_list([1, 34, 64, 20], [20, 34, 64, 75]))


# 8
def replacement(text):
    text.insert(3, 42)

    return text


print(replacement([1, 2, 3, 4, 5]))


# 9
def del_5(text):

    result = []

    for i in text:
        if i != 5:
            result.append(i)

    return result


print(del_5(list(range(1, 7))))


# 10
def even_num(text):

    lst = []

    for i in text:
        if i % 2 == 0:
            lst.append(i)

    return lst


print(even_num(list(range(0, 10))))


# 11
def repeat_letters(text):  # через метод
    return text.count("apple")


print(repeat_letters(["apple", "apple", "orange"]))


# 11.1
def repeat_letters_1(text):  # через цикл for
    count = 0
    for i in text:
        if i == "apple":
            count += 1

    return count


print(repeat_letters_1(["apple", "apple"]))


# 12
def len_big3(text):
    result = []

    for i in text:
        if len(i) > 3:
            result.append(i)

    return result


print(len_big3(["Ооп", "говорят", "дается", "тяжело"]))


# 13
def squares_elements(text):

    result = []

    for i in text:
        result.append(i ** 2)

    return result


print(squares_elements(list(range(0, 10))))


# 14
def negative_number(text):
    result = []

    for i in text:
        if i < 0:
            result.append(0)
        else:
            result.append(i)

    return result


print(negative_number([-23, -1, 10, 20, 30]))


# 15
def sort_list(text):
    text.sort(key=len)

    return text


print(sort_list(["Питон", "веселый", "если", "всё", "знаешь"]))


# 16
def even_indices(text):

    even = []
    odd = []

    for i, x in enumerate(text):
        if i % 2 == 0:
            even.append(x)
        else:
            odd.append(x)

    return even, odd


print(even_indices([10, 20, 30, 40, 50, 60]))


# 17
def unification(text1, text2):
    result = list(set(text1) & set(text2))
    return result


print(unification([1,2,3],[1,2,3]))


# 18
def count_list(text):

    new_dict = {}

    for i in text:
        if i in new_dict:
            new_dict[i] += 1
        else:
            new_dict[i] = 1

    return new_dict


print(count_list(["python", "dns", "dns"]))


# 19 не понял как решить это


# 20
def more_one(text):

    new_list = []

    for i in text:
        if text.count(i) == 1:
            new_list.append(i)

    return new_list


print(more_one([1,1,2,3,4,5]))





