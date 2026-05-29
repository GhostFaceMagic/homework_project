# 1
def user_information(name, age, city):
    user = {
        "name": name,
        "age": age,
        "city": city
    }
    return user


print(user_information("Рауф", 22, "Псков"))


# 2
def search_key(dic, key):
    return dic.get(key)


print(search_key({"name": "Рауф", "age": 22}, "city"))


# 3
def add_key_1(dic):
    dic["job"] = "developer"
    return dic


print(add_key_1({"name": "Рауф", "age": 22}))


# 4
def del_key(dic):
    del_elem = dic.pop("age")

    return f"{dic}, Удаленный элемент: {del_elem}"


print(del_key({"name": "Рауф", "age": 22}))


# 5
def presence_key(dic, key):
    return key in dic


print(presence_key({"name": "Рауф", "age": 22}, "city"))


# 6
def merger(dic1, dic2):
    dic1.update(dic2)
    return dic1


print(merger({"name": "Рауф", "age": 22}, {"name": "Dmity"}))


# 6.1
def merger_1(dic1, dic2):
    new_dict = {**dic1, **dic2}

    return new_dict


print(merger_1({"name": "Рауф", "age": 22}, {"name": "Dmity"}))


# 7
import copy


def deep_copy(dic):
    deep_cop = copy.deepcopy(dic)
    return deep_cop


print(deep_copy({"name": "Рауф", "age": 22}))


# 8
def add_key_2(dic):
    for key, value in dic.items():
        dic[key] += 1

    return dic


print(add_key_2({"a": 1, "b": 2, "c": 3}))


# 9
def clear_dict(dic):
    dic.clear()

    return dic


print(clear_dict({"a": 1, "b": 2, "c": 3}))


# 10
def key_exchange_value(dic):
    change = {}

    for key, value in dic.items():
        change[value] = key

    return change


print(key_exchange_value({"a": 1, "b": 2, "c": 3}))


# 11
def return_key_value(dic):
    list1 = []
    list2 = []

    for key, value in dic.items():
        list1.append(key)
        list2.append(value)

    return f"Key: {list1},\nValue: {list2}"


print(return_key_value({"a": 100, "b": 200, "c": 300}))


# 12
def find_42(dic, name_key):
    lis = []

    for key, value in dic.items():

        if value == name_key:
            lis.append(key)

    if lis:
        return lis
    else:
        return "Пусто"


print(find_42({"a": 100, "b": 200, "c": 300}, 100))


# 13
def sorting_keys(dic):
    return dict(sorted(dic.items()))


print(sorting_keys({"c": 300, "a": 100, "b": 200}))


# 14
def sort_value(dic):
    return sorted(dic.items(), key=lambda para: para[1])


print(sort_value({"Spider-Man": 80, "Batman": 65, "Super-Man": 85}))



# 15
def big_ten(dic):
    new_dict = {}

    for key, value in dic.items():
        if value > 10:
            new_dict[key] = value

    return new_dict


print(big_ten({"c": 3, "a": 1, "b": 20}))


# 16
def cortege_list(dic):
    new_dict = list(dic.items())
    return new_dict


print(cortege_list({"c": 3, "a": 1, "b": 20}))


# 17
def count_string(stri):
    new_dict = {}

    for key in stri:
        if key in new_dict:
            new_dict[key] += 1
        else:
            new_dict[key] = 1

    return new_dict


print(count_string("frghhh"))


# 18
def dict_to_string(dic):
    new_list = []

    for key, value in dic.items():
        general = f"{key}: {value}"
        new_list.append(general)

    return ", ".join(new_list)


print(dict_to_string({"key": "value", "key1": "value1"}))


# 19
def extracting_key(dic):  # так же можно через get, либо же по циклу for
    return dic["a"]["b"]["c"]


print(extracting_key({'a': {'b': {'c': 2}}}))


# 20
def max_value(text):
    return max(text, key=text.get)


print(max_value({"c": 3, "a": 1, "b": 20}))


# 21
def dictionary_key():
    new_dict = {}

    for i in range(1, 6):
        new_dict[i] = i ** 2

    return new_dict


print(dictionary_key())





# def dictionary_key(text):
#     new_dict = {}
#     for index, value in enumerate(text.values(), start=1):
#         new_dict[index] = value ** 2
#
#     return new_dict
#
#
# print(dictionary_key({"a": 2, "b": 3, "c": 4, "d": 5, "e": 6 }))

