# from datetime import date
# # 1 - Ask for the user's name and age, then print "Hi Siddhnath, you'll be 30 in 2029" with the right numbers.

# username = input("what's your name? ")
# age = int(input("what's your age? "))

# value = 2029 - date.today().year
# print("value", value)

# print(f"Hi {username}, you'll be {age + value} in 2029")

# # Swap two variables
# a = 10
# b = 20

# a, b = b, a

# print(a, b)

# # Convert a temperature from Celsius to Fahrenheit.
# celsius = int(input('enter temperature in celsius '))
# fahrenheit = (celsius * 9/5) + 32
# print("fahrenheit", fahrenheit)


# # Check whether a number is even or odd.
# number = int(input("enter your number: "))

# if number % 2 == 0:
#     print("number is even")
# else:
#     print("number is odd")

# # Find the largest of three numbers without using max().
# numbers = [-3, 7, 2]

# largest = numbers[0]

# for i in numbers:
#     if i > largest:
#         largest = i

# print(largest)

# # Check whether a year is a leap year.
# year = int(input("enter year: "))

# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("Leap year")
# else:
#     print("Non-leap year")

# # Take marks (0–100) and print the grade: A (90+), B (75+), C (50+), otherwise Fail.
# number = int(input("enter your number: "))

# if 100 >= number >= 90:
#     print('A') 
# elif 90 > number >= 75:
#     print('B')
# elif 75 > number >= 50:
#     print('C')
# elif 0 <= number < 50:
#     print('Fail')
# else:
#     print("Invalid numbers, Please enter between 0-100")


# # Print the multiplication table of any number.

# number = int(input("enter your number: "))
# n = 0

# while n <= 10:
#     print(number * n)
#     n += 1

# # Find the sum of digits of a number, for example 1234 gives 10.

# number = input("enter your number: ")
# n = 0

# for i in number:
#   n += int(i)

# print(n)

# # Reverse a number, for example 1234 gives 4321.
# number = int(input("enter your number to reverse: "))

# reverse = 0

# while number > 0:

#     lastdigit = number % 10
#     reverse = reverse * 10 + lastdigit
#     number = number // 10

# print(reverse)


# # Star pattern - Print this pattern for n = 4:
# n = 4
# iteration = 0
# for i in range(n):
#     for j in range(i + 1):
#         print('*', end='')
#     print('')

# # Count the vowels in a string.
# word = input('enter your word: ').lower()
# vowels = {'a' : 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
# # consonants = 0

# for i in word:
#     if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
#         vowels[i] += 1
# else:
#     print('rest are consonants')

# print(vowels)

# # Check whether a string is a palindrome, ignoring case.
# number = input("enter your value: ").lower()
# palindrome = True

# halfway = len(number) // 2

# for i in range(halfway):
        
#     if number[i] == number[len(number) - (i + 1)]:
#         continue
#     else:
#         palindrome = False
#         break

# print('Input is palindrome' if palindrome else 'it is not palindrome')

# Remove duplicates from a list while keeping the order.

# values = [7,1,2,3,2,4,8,4,5]
# newlist = []

# for i in values:
#     print(i)
#     if i in newlist:
#         continue
#     else:
#         newlist.append(i)


# Find the second largest number in a list.
my_list = [7, 7]

largest = my_list[0]
second_largest = None

# part-1
for i in my_list:
    if i > largest:
        largest = i
# part-2
else:
    for i in my_list:
        if i == largest:
            continue
        if second_largest is None: 
            second_largest = i
        elif i > second_largest:
            second_largest = i

print("largest", largest)
print("second_largest", second_largest)

# # Count how often each word appears in a sentence, using a dict.
# word_dict = {}

# sentence = "Hi, are you Hi"
# newsentence = sentence.replace(',', '').replace(';', ' ')

# print("newsentence", newsentence)

# for i in newsentence.split(' '):
#     print(i)
#     if i in word_dict:
#         word_dict[i] += 1
#     else:
#         print("doesn't exists")
#         word_dict.update({i : 1})

# print(word_dict)


# # Prime or not
# number = int(input("enter your number: "))

# if number <= 1:
#     print("number should be greater than 2")

# else:
#     squareroot = round(number ** 0.5)

#     for i in range(2, squareroot + 1):
#         if number % i == 0:
#             print(f'divisible by {i} - non prime number')
#             break
#     else:
#         print(f"{number} is prime number")


# # print first n fibonacci numbers

# number = int(input("enter your number: "))

# a = 0 
# b = 1

# for i in range(number):

#     print(a)

#     a, b = b, a+b
