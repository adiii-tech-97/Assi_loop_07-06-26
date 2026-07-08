print("Assingment_6")

print("---------------")

numbers = [12, -5, 18, -20, 34, -7, 0]

positive = 0
negative = 0

for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1

print("Positive Numbers:", positive)
print("Negative Numbers:", negative)


print("------------------------------")


for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i, end=" ")


print("---------------------")

num = 5
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial =", factorial)


print("---------------------")
        
text = "Python"
reverse = ""

for i in text:
    reverse = i + reverse

print(reverse)

print("----------------------")

numbers = [12, 17, 24, 31, 40, 55]

total = 0

for num in numbers:
    if num % 2 == 0:
        total += num

print("Sum of Even Numbers =", total)


print("----------------------")


for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()



print("----------------------")


for i in range(1, 6):
    for j in range(i):
        print(chr(65 + j), end=" ")
    print()


print("----------------------")


numbers = [2, 5, 7, 2, 9, 5, 10]

print("Duplicate Elements:")

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j]:
            print(numbers[i])

print("----------------------")

prices = [120, 450, 99, 250, 180]

total = 0

print("Shopping Bill")
for price in prices:
    print(price)
    total += price

print("Total Amount =", total)


print("----------------------")


attendance = ["Present", "Absent", "Present", "Present", "Absent"]

present = 0
absent = 0

for status in attendance:
    if status == "Present":
        present += 1
    else:
        absent += 1

print("Total Present =", present)
print("Total Absent =", absent)


print("-------------------------=------")