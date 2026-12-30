# my_tuple = ()
#
# print(my_tuple)
# print(type(my_tuple))

# my_tuple = tuple("test")
#
# print(my_tuple)

# my_tuple = (1, 2, 3, 4, 5)

# print(len(my_tuple))

# print(my_tuple[0])
# my_tuple[0] = 9


# mixed_tuple = (1, "Alex", True, 3.14, None, [1, 2, 3])
#
# mixed_tuple[-1][2] = 4
#
# print(mixed_tuple)


# my_tuple = (4, )
#
# print(type(my_tuple))

# empty_tuple = ()
#
# print(id(empty_tuple))
#
# empty_tuple = empty_tuple + (1, 2, 3)
#
# print(id(empty_tuple))
#
# print(empty_tuple)


# names_tuple = ("Alex", "John", "Otar")
#
# names_list = list(names_tuple)
#
# names_list.append("Andrei")
#
# names_tuple = tuple(names_list)
#
# print(names_tuple)

#
# *a, b, c = 1, 2, 8, 9
#
# print(a)
# print(b)
# print(c)

# a = 1, 4, 5
#
# print(type(a))


# names = ["Alex", "John", "Otar", "Andrei"]
# ages = [35, 25, 45, 36]
#
# for i in range(len(names)):
#     print(f"{names[i]} is {ages[i]} years old")


# my_dict = {}

# my_dict = dict()
#
# print(my_dict)
# print(type(my_dict))

# persons_dict = {"alex": 35, "john": 25, "otar": 45, "andrei": 36}

# print(len(persons_dict))
# print(persons_dict)

# persons_dict = {
#     "alex": 35,
#     "john": 25,
#     "otar": 45,
#     "andrei": 36
# }

# my_dict = {
#     "int": 1,
#     "float": 1.1,
#     "str": "alex",
#     "bool": True,
#     "tuple": (1, 2, 3),
#     "list": [1, 2, 3],
#     "dict": {"int": 1, "float": 1.1, "str": "alex", "bool": True}
# }

# print(my_dict)
#
# my_dict = {
#     "str": "This is a string",
#     1: "This is an int",
#     1.1: "This is a float",
#     True: "This is a bool",
#     (1, 2, 3): "This is a tuple",
#     None: "This is a None",
# }
#
# print(len(my_dict))
# print(my_dict)

# names = {
#     "alex": 35,
#     "john": 25,
#     "otar": 45,
#     "andrei": 36,
#     "mariam": 25,
#     "ana": 35,
# }

# print(names["otar"])
# print(names["Ana"])

# names["ana"] = 45
# del names["ana"]

# print(names)


# names = {
#     "alex": 35,
#     "john": 25,
#     "otar": 45,
#     "andrei": 36,
#     "mariam": 25,
#     "ana": 35,
# }
#
# for i in names:
#     print(f"{i} is {names[i]} years old")

# print(names.get("temo", "name not found"))

# popped = names.pop("ana")
# print(popped)

# popped = names.popitem()
# print(popped)
# print(names)

# names = {
#     "alex": 35,
#     "john": 25,
#     "otar": 45,
#     "andrei": 36,
#     "mariam": 25,
#     "ana": 35,
# }

# print(list(names.keys()))
# print(list(names.values()))
# print(list(names.items()))



# names.update({"ia": 45, "nika": 35})
# names.setdefault("ana", 45)
#
# print(names)

# for key, value in names.items():
#     print(f"{key} is {value} years old")

# my_dict = {i: i + 2 for i in range(1, 11)}
#
# print(my_dict)

# my_dict = {
#     "str": "This is a string",
#     1: "This is an int",
#     1.1: "This is a float",
#     True: "This is a bool",
#     (1, 2, 3): "This is a tuple",
#     None: "This is a None",
# }
#
# print(my_dict[(1, 2, 3)])

# my_set = {5, 8, 4, 9, 8, 0, 12}

# print(type(my_set))
# print(my_set)

# print(len(my_set))
# print(5 in my_set)

# for i in my_set:
#     print(i)

# my_set = {150, 25, -180, 17}
#
# print(my_set)

# names_set = {"alex", "john", "otar", "andrei", "mariam", "ana"}

# print(names_set)

# mixed_set = {1, "Alex", True, 3.14, None, 1}
#
# print(mixed_set)

# names_set = {"alex", "john", "otar", "andrei", "mariam", "ana"}
#
# names_list = list(names_set)
#
# print(names_list)

# popped_item = names_set.pop()

# print(popped_item)
# print(names_set)

# names_set.discard("ana")


# names_list = ["alex", "john", "otar", "andrei", "mariam", "ana", "alex"]
#
# names_set = set(names_list)
#
# print(names_set)







