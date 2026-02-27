#Question 1
print((3+10**2/2) or 70.0)

#Question 2
import random

random_numbers = []

for i in range(10):
    random_numbers.append(random.randint(1, 100))

# From her now we can modifi the list
for i in range(len(random_numbers)):

    # If number is greater than 80 then we replace with negative value
    if random_numbers[i] > 80:
        random_numbers[i] = -random_numbers[i]

    # If number is lower than 40 then we replace with sum of digitsss
    elif random_numbers[i] < 40:
        number = random_numbers[i]

        # Convert number to string to access digits
        number_str = str(number)

        digit_sum = 0

        # Add each digit
        for digit in number_str:
            digit_sum += int(digit)

        random_numbers[i] = digit_sum


print(random_numbers)


#Question 3
# List example (mutable)

workout = ["squats", "bench", "deadlift"]

# Change element using indexing
workout[0] = "lunges"

# Add new element using append (we saw this in class)
workout.append("pullups")

print(workout)

# String example (immutable)

ticket = "Paris"
# ticket[0] = "L"  # This would give an error
# Create a new string using slicing and concatenation
new_ticket = "L" + ticket[1:]

print(ticket)       # original string
print(new_ticket)   # new modified string




#Question 4

def palindrome(word):
    if word == word[::-1]:
        return True
    else:
        return False

print(palindrome("1414884937242655719669145562427394884141"))
print(palindrome("6800923757255865070000705685527573290086"))
print(palindrome("9847255590886266818998186626880955527489"))
print(palindrome("6892149109325320763773670235239019412986"))


#Question 5
# A simple function to check if a URL is valid
# We only use string methods and if conditions (things seen in class)

def is_valid_url(url):
    # First, check that it is a string
    if type(url) != str:
        return False

    # A valid URL usually starts with http:// or https://
    if url.startswith("http://") or url.startswith("https://"):

        # It should contain at least one dot (.)
        if "." in url:

            # It should not contain spaces
            if " " not in url:
                return True

    return False


# Test examples
print(is_valid_url("https://www.google.com"))
print(is_valid_url("http://example.org"))
print(is_valid_url("www.google.com"))
print(is_valid_url("https://google com"))


#Question 6

a = 10
a = a + 2
print(a*2)
a = 19
print(a+3)
a = a // 2
print(a)

#Question 7

def days_since_birthday(birthday):
    # birthday format: "DD-MM-YYYY"
    parts = birthday.split("-")

    birth_year = int(parts[2])

    # We use the current year manually (since we cannot import anything)
    current_year = 2026

    # Number of full years (excluding birth year and current year)
    full_years = current_year - birth_year - 1

    # Days in those full years
    days = full_years * 365

    return days


# Example
print(days_since_birthday("10-03-2003"))


#Question 9

import datetime

a = 3
b = 4
today = datetime.datetime.today()
day_of_week = today.weekday()
month_of_year = today.month
a = a + day_of_week
b += month_of_year

print(a)
print(b)
c = a + b
print(c)
d = "abc" * (c // 3)
print(d)




#Question 10
def longest_word_starting_with_c(filename):
    longest_word = ""
    special_chars = ".,';?!-\n"

    with open(filename) as f:
        for line in f:
            line = line.lower()  # make everything lowercase

            for c in special_chars:  # remove special characters
                line = line.replace(c, "")

            words = line.split(" ")  # extract words

            for word in words:
                if len(word) == 0:
                    continue

                # check if word starts with "c"
                if word[0] == "c":

                    # check if it is longer than current longest
                    if len(word) > len(longest_word):
                        longest_word = word

    return longest_word


print(longest_word_starting_with_c("txtC.txt"))
