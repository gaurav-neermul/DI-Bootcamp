# dictionaries are defined by enclosing a list of key-value pairs in curly braces {}.
# A colon : is used to separate each key from its associated value:
# my_dict = {
#     <KEY1>: <VALUE1>,
#     <KEY2>: <VALUE2>,
#     <KEY3>: <VALUE3>
# }

# rick_dict = {
#     "first_name" : "Rick",
#     "last_name"  : "Sanchez"
# }
# Keys need to be declared as strings with quotation marks. Values can be of any type.

# my_dog = {
#   'name': 'Rufus',
#   'age': 4,
#   'good_dog': True
# }
# print(my_dog)
# print(rick_dict)

# to access data, is just matter of referencing to the key of that value between []
# it is similar like accessing values from a list, but instead of iindex of the value, we use the name of its key

# print(my_dog["name"])

# print(f"The last name of rick is: {rick_dict["last_name"]}")

a_dict = {
    "colour" : "blue",
    "fruit" : "apple",
    "pet" : "dog"
}
print(f"original dict: {a_dict}")
print(a_dict.items())
# output: dict_items([('colour', 'blue'), ('fruit', 'apple'), ('pet', 'dog')])

# the items() method returns a view object that displays a list of dictionary's key value tuple pairs

for key,value in a_dict.items():
    print(f"{key} -> {value}")
    
# # output
# color -> blue
# fruit -> apple
# pet -> dog 