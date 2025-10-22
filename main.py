# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 11: Get each digit from a number in the reverse order.
# For example, If the given integer number is 7536, the output shall be “6 3 5 7“, with a space separating the digits.
# Given
"""
number = 7536
# Output 6 3 5 7
"""

NUMBER = 7536
# casting NUMBER as a string so you can reverse it with reversed()
MYSTRING = str(NUMBER)

for x in reversed(MYSTRING):
    # prints out the new reversed string by index and adds a space instead of new line
    print(x, end=" ")
