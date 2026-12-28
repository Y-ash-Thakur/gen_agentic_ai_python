# # Boolean and logical operator data type example

# is_boiling = True
# stir_count = 5
# total_actions = stir_count + is_boiling # upcasting
# print(f"Total actions: {total_actions}")

# milk_present = 1
# print(f"Is there milk? {bool(milk_present)}")

# water_hot = True
# tea_added = False

# can_serve = water_hot and tea_added
# print(f"Can we serve tea? {can_serve}")

# subject = "Python"
# print(subject[::-1])

# name = "hello"

# name = "H" + name[1:]

# print(name)
# print(name[:])

# word = ["hello", "world"]

# result = " ".join(word)

# print(result)

# print(ord("a"))
# print(chr(97))

# name = "hello My name is Agentic AI"
# # result = name.split()
# # result = name.isdigit()
# print("hello" in name)

numbers = [1,2,3,4,5,6,7,8,9]

squares = [x*x for x in numbers]

even = [x for x in numbers if x % 2 == 0]

even_squares = [x*x for x in numbers if x % 2 ==0]

result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]

print(result)

names = ["Agentic AI", "Python", "Data Science", "Machine Learning"]

uppercase_name = [name.upper() for name in names if len(name) > 8]

# for name in names:
#     if len(name) > 8:
#         uppercase_name.append(name.upper())