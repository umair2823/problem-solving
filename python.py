# Python Problem Solving Practice
# 30 Problems - Easy to Advanced
# Solutions avoid common built-in functions where practical.
# Try each problem yourself before reading the solution.

# ============================================================
# LEVEL 1 - VERY EASY
# ============================================================

# 1. Even or Odd
num = int(input("1. Enter number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 2. Positive, Negative or Zero
num = int(input("\n2. Enter number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 3. Largest of Two Numbers
a = int(input("\n3. Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)


# 4. Largest of Three Numbers
a = int(input("\n4. Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c

print("Largest:", largest)


# 5. Leap Year
year = int(input("\n5. Enter year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not Leap Year")


# 6. Print 1 to N
n = int(input("\n6. Enter number: "))
i = 1
while i <= n:
    print(i)
    i = i + 1


# 7. Sum 1 to N
n = int(input("\n7. Enter number: "))
i = 1
total = 0

while i <= n:
    total = total + i
    i = i + 1

print("Sum:", total)


# 8. Multiplication Table
num = int(input("\n8. Enter number: "))
i = 1

while i <= 10:
    result = num * i
    print(num, "x", i, "=", result)
    i = i + 1


# 9. Count Digits
num = int(input("\n9. Enter number: "))
count = 0

if num == 0:
    count = 1
else:
    if num < 0:
        num = -num

    while num > 0:
        num = num // 10
        count = count + 1

print("Digits:", count)


# 10. Reverse a Number
num = int(input("\n10. Enter number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse:", reverse)


# ============================================================
# LEVEL 2 - BASIC PROBLEM SOLVING
# ============================================================

# 11. Palindrome Number
num = int(input("\n11. Enter number: "))
original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# 12. Count Even and Odd Numbers
numbers = [10, 15, 20, 25, 30, 35]

even = 0
odd = 0
i = 0

while i < 6:
    if numbers[i] % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
    i = i + 1

print("\n12. Even:", even)
print("Odd:", odd)


# 13. Find Maximum in List
numbers = [10, 25, 5, 40, 15]

largest = numbers[0]
i = 1

while i < 5:
    if numbers[i] > largest:
        largest = numbers[i]
    i = i + 1

print("\n13. Largest:", largest)


# 14. Find Minimum in List
numbers = [10, 25, 5, 40, 15]

smallest = numbers[0]
i = 1

while i < 5:
    if numbers[i] < smallest:
        smallest = numbers[i]
    i = i + 1

print("\n14. Smallest:", smallest)


# 15. Calculate Average
numbers = [10, 20, 30, 40, 50]

total = 0
count = 0
i = 0

while i < 5:
    total = total + numbers[i]
    count = count + 1
    i = i + 1

average = total / count
print("\n15. Average:", average)


# 16. Count Vowels
text = input("\n16. Enter text: ")

count = 0
i = 0

while i < len(text):
    if text[i] == "a":
        count = count + 1
    elif text[i] == "e":
        count = count + 1
    elif text[i] == "i":
        count = count + 1
    elif text[i] == "o":
        count = count + 1
    elif text[i] == "u":
        count = count + 1

    i = i + 1

print("Vowels:", count)


# 17. Reverse a String
text = input("\n17. Enter text: ")
reverse = ""
i = 0

while i < len(text):
    reverse = text[i] + reverse
    i = i + 1

print("Reverse:", reverse)


# 18. Palindrome String
text = input("\n18. Enter text: ")
reverse = ""
i = 0

while i < len(text):
    reverse = text[i] + reverse
    i = i + 1

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# 19. Factorial
n = int(input("\n19. Enter number: "))
factorial = 1
i = 1

while i <= n:
    factorial = factorial * i
    i = i + 1

print("Factorial:", factorial)


# 20. Prime Number
num = int(input("\n20. Enter number: "))

if num < 2:
    print("Not Prime")
else:
    i = 2
    prime = True

    while i < num:
        if num % i == 0:
            prime = False
            break
        i = i + 1

    if prime:
        print("Prime")
    else:
        print("Not Prime")


# ============================================================
# LEVEL 3 - MEDIUM
# ============================================================

# 21. Fibonacci Series
n = int(input("\n21. How many Fibonacci terms? "))

a = 0
b = 1
i = 1

while i <= n:
    print(a)
    next_number = a + b
    a = b
    b = next_number
    i = i + 1


# 22. Second Largest Number
numbers = [10, 25, 5, 40, 30]

largest = numbers[0]
second = numbers[0]
i = 1

while i < 5:
    if numbers[i] > largest:
        second = largest
        largest = numbers[i]
    elif numbers[i] > second and numbers[i] != largest:
        second = numbers[i]

    i = i + 1

print("\n22. Largest:", largest)
print("Second Largest:", second)


# 23. Remove Duplicates
numbers = [1, 2, 2, 3, 4, 4, 5]
unique = []

i = 0

while i < 7:
    found = False
    j = 0

    while j < len(unique):
        if unique[j] == numbers[i]:
            found = True
            break
        j = j + 1

    if found == False:
        unique.append(numbers[i])

    i = i + 1

print("\n23. Unique:", unique)


# 24. Count Frequency
numbers = [1, 2, 2, 3, 3, 3, 4]

i = 0

print("\n24. Frequency:")

while i < 7:
    count = 0
    j = 0

    while j < 7:
        if numbers[i] == numbers[j]:
            count = count + 1
        j = j + 1

    print(numbers[i], "appears", count, "times")
    i = i + 1


# 25. Common Elements
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

i = 0

print("\n25. Common elements:")

while i < 5:
    j = 0

    while j < 5:
        if list1[i] == list2[j]:
            print(list1[i])
        j = j + 1

    i = i + 1


# ============================================================
# LEVEL 4 - ADVANCED PROBLEM SOLVING
# ============================================================

# 26. Two Sum
numbers = [2, 7, 11, 15]
target = 9

i = 0

print("\n26. Two Sum:")

while i < 4:
    j = i + 1

    while j < 4:
        if numbers[i] + numbers[j] == target:
            print("Numbers:", numbers[i], numbers[j])
            print("Indexes:", i, j)

        j = j + 1

    i = i + 1


# 27. Find Duplicate
numbers = [1, 3, 4, 2, 2]

i = 0

print("\n27. Duplicate:")

while i < 5:
    j = i + 1

    while j < 5:
        if numbers[i] == numbers[j]:
            print("Duplicate:", numbers[i])
        j = j + 1

    i = i + 1


# 28. Maximum Subarray Sum
numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

maximum = numbers[0]
i = 0

while i < 9:
    total = 0
    j = i

    while j < 9:
        total = total + numbers[j]

        if total > maximum:
            maximum = total

        j = j + 1

    i = i + 1

print("\n28. Maximum Subarray Sum:", maximum)


# 29. Binary Search
numbers = [2, 4, 6, 8, 10, 12, 14]
target = 10

left = 0
right = 6
found = False

while left <= right:
    middle = (left + right) // 2

    if numbers[middle] == target:
        print("\n29. Found at index:", middle)
        found = True
        break

    elif numbers[middle] < target:
        left = middle + 1

    else:
        right = middle - 1

if found == False:
    print("\n29. Not Found")


# 30. ATM Program
balance = 10000

while True:
    print("\n===== ATM =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Your balance is:", balance)

    elif choice == "2":
        amount = int(input("Enter amount: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    elif choice == "3":
        amount = int(input("Enter amount: "))

        if amount <= 0:
            print("Invalid amount")

        elif amount > balance:
            print("Insufficient balance")

        else:
            balance = balance - amount
            print("Withdrawal successful")
            print("Remaining balance:", balance)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice")


# ============================================================
# PRACTICE RULE
# ============================================================
# Try to solve each problem yourself before looking at the
# solution. First understand the logic, then write the code.
#
# Recommended order:
# 1-10   -> if/else, loops, arithmetic
# 11-20  -> numbers, strings, lists, nested logic
# 21-25  -> medium list problems
# 26-30  -> DSA-style problem solving
#
# After mastering these, move to:
# Functions -> Recursion -> Searching -> Sorting ->
# Two Pointers -> Sliding Window -> Hashing -> Stack/Queue ->
# Linked List -> Trees -> Graphs -> Dynamic Programming
