# ```python
# print("=== Task 1 ===")
# for num in range(1, 6):
#     if num % 2 == 0:
#         print(f"Number {num} is even.")
#     else:
#         print(f"Number {num} is odd.")
#
# print("\n=== Task 2 ===")
# values = [10, 20, 30, 40]
# total = 0
# for value in values:
#     total += value
#     print(f"Added {value}. Running total is {total}.")
# print(f"Total Sum: {total}")
#
# print("\n=== Task 3 ===")
# print("-------Email Greetings Generated--------")
# student_names = ["Ram", "Hari", "Sita"]
# for name in student_names:
#     print(f"Hi {name}, your course approval is ready")
#
# print("\n=== Task 4 ===")
# chapter_pages = [45, 30, 50, 40]
# print("--- Book Chapter Summary ---")
# for chapter_num, pages in enumerate(chapter_pages, start=1):
#     print(f"Chapter {chapter_num} has {pages} pages.")
#
# print("\n=== Task 5 ===")
# numbers = [4, 5, 3, 2]
# product = 1
# for num in numbers:
#     product *= num
# print(f"Product of {numbers} is: {product}")
#
# print("\n=== Task 6 ===")
# number = 11
# for i in range(1, 11):
#     print(f"{number} x {i} = {number * i}")
#
# print("\n=== Task 7 ===")
# my_list = [3, 2, 1, 4, 5]
# reversed_list = []
# for item in my_list:
#     reversed_list = [item] + reversed_list
# print(reversed_list)
#
# print("\n=== Task 8 ===")
# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# common_elements = []
# for num in list1:
#     if num in list2:
#         common_elements.append(num)
# print(f"Common elements: {common_elements}")
#
# print("\n=== Task 9 ===")
# lst = [1, 2, 3, 4]
# print(lst[0], lst[3])
#
# print("\n=== Task 10 ===")
# text = "Education is important"
# result = ""
# for char in text:
#     if char.lower() not in "aeiou":
#         result += char
# print("String without vowels:", result)
#
# print("\n=== Task 11 ===")
# sentence = "Loops are Fun"
# vowels = 0
# consonants = 0
# for char in sentence.lower():
#     if char.isalpha():
#         if char in "aeiou":
#             vowels += 1
#         else:
#             consonants += 1
# print("vowels:", vowels)
# print("consonants:", consonants)
#
# print("\n=== Task 12 ===")
# numbers = [1, 2, 3, 4, 5]
# odd_numbers = []
# even_numbers = []
# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)
#     else:
#         odd_numbers.append(num)
# print(f"Odd numbers: {odd_numbers}")
# print(f"Even numbers: {even_numbers}")
#
# print("\n=== Task 13 ===")
# num = 17
# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "is not a prime number")
#             break
#     else:
#         print(num, "is a prime number")
# else:
#     print(num, "is not a prime number")
#
# print("\n=== Task 14 ===")
# mixed_list = [1, 2, 3, 4, "a", "b"]
# integers = []
# strings = []
# for item in mixed_list:
#     if isinstance(item, int):
#         integers.append(item)
#     elif isinstance(item, str):
#         strings.append(item)
# print(f"Integers: {integers}")
# print(f"Strings: {strings}")
#
# print("\n=== Task 15 ===")
# input_string = "Python3.10 is great!"
# digit_count = 0
# letter_count = 0
# for char in input_string:
#     if char.isdigit():
#         digit_count += 1
#     elif char.isalpha():
#         letter_count += 1
# print(f"Digits: {digit_count}")
# print(f"Letters: {letter_count}")
#
# print("\n=== Task 16 ===")
# valid_username = "admin"
# valid_password = "password123"
# username = "admin"
# password = "password123"
# if username == valid_username and password == valid_password:
#     print("Login successful!")
# else:
#     print("Invalid username or password!")
#
# print("\n=== Task 17 ===")
# number = 24
# if number % 2 == 0:
#     print(f"{number} is even")
# else:
#     print(f"{number} is odd")
#
# print("\n=== Task 18 ===")
# number = 5
# factorial = 1
# for i in range(1, number + 1):
#     factorial *= i
# print(f"Factorial of {number} is: {factorial}")
#
# print("\n=== Task 19 ===")
# for i in range(1, 9):
#     print(f"\nMultiplication table of {i}:")
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i * j}")
#
# print("\n=== Task 20 ===")
# lst = [1, 2, 3, 4]
# print(lst[0], lst[1])
#
# print("\n=== Task 21 ===")
# start = 1
# end = 10
# total = 0
# for num in range(start, end + 1):
#     if num % 2 != 0:
#         total += num
# print("Sum of odd numbers:", total)
#
# print("\n=== Task 22 ===")
# start = 1
# end = 10
# total = 0
# for num in range(start, end + 1):
#     if num % 2 == 0:
#         total += num
# print("Sum of even numbers:", total)
#
# print("\n=== Task 23 ===")
# input_string = "Hello World Python"
# space_count = 0
# for char in input_string:
#     if char == ' ':
#         space_count += 1
# print(f"Number of spaces: {space_count}")
#
# print("\n=== Task 24 ===")
# numbers = [1, 2, 3, 4]
# result = []
# for num in numbers:
#     result.append(num ** 3)
# print(result)
#
# print("\n=== Task 25 ===")
# a = "programming"
# reverse = a[::-1]
# print(reverse)
#
# print("\n=== Task 26 ===")
# for i in range(50):
#     print(i)
#     if i == 7:
#         break
#
# print("\n=== Task 27 ===")
# input_string = "Hello"
# for letter in input_string:
#     print(letter)
#
# print("\n=== Task 28 ===")
# a = ["ram", "shyam", 1, 2]
# for item in a:
#     if isinstance(item, str):
#         print(f"Hello! {item}")
#
# print("\n=== Task 29 ===")
# a = ["ram", "shyam"]
# result = []
# for item in a:
#     result.append(f"Dr.{item}")
# print(result)
#
# print("\n=== Task 30 ===")
# numbers = [1, 2, 3, 4, 5]
# square_list = []
# for num in numbers:
#     square_list.append(num ** 2)
# print(square_list)
#
# print("\n=== Task 31 ===")
# lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
# positive_list = []
# for num in lst1:
#     if num > 0:
#         positive_list.append(num)
# print(positive_list)
#
# print("\n=== Task 32 ===")
# numbers = [0, 1, 2, 3, 4, 5, 6]
# for num in numbers:
#     if num != 3 and num != 6:
#         print(num)
#
# print("\n=== Task 33 ===")
# list1 = [1, "Hello", 3.5, True]
# list2 = []
# for item in list1:
#     list2.append(type(item))
# print(list2)
#
# print("\n=== Task 34 ===")
# for i in range(5):
#     print(i)
# else:
#     print("Done")
#
# print("\n=== Task 35 ===")
# for num in range(105, 6, -7):
#     print(num, end=" ")
# print()
#
# print("\n=== Task 36 ===")
# bad_chars = [';', ':', '!', '*', ' ']
# string = "py;th* o:n ! ;py * t*h:o !n"
# result = ""
# for char in string:
#     if char not in bad_chars:
#         result += char
# print(result)
#
# print("\n=== Task 37 ===")
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_count = 0
# odd_count = 0
# for num in numbers:
#     if num % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1
# print(f"Even numbers: {even_count}")
# print(f"Odd numbers: {odd_count}")
#
# print("\n=== Task 38 ===")
# total = 0
# for num in range(3, 100):
#     if num % 3 == 0 or num % 5 == 0:
#         total += num
# print("Sum =", total)
#
# print("\n=== Task 39 ===")
# even_sum = 0
# odd_sum = 0
# for num in range(1, 101):
#     if num % 2 == 0:
#         even_sum += num
#     else:
#         odd_sum += num
# print(f"Sum of even numbers (1-100): {even_sum}")
# print(f"Sum of odd numbers (1-100): {odd_sum}")
#
# print("\n=== Task 40 ===")
# list1 = [10, 20, 10, 30, 10, 40, 50]
# target = 10
# count = 0
# for num in list1:
#     if num == target:
#         count += 1
# print("10 appears", count, "times")
# ```