print("Assingment_2")

print("----------------")

name ="Aditya"
for i in range(10):
    print(name)

print("---------------------")

for i in range(1,101):
    print(i)

print("------------------")

for i in range(1,101):
    print(i,"square =",i**2)

print("--------------------")


for i in range(1,101):
    print(i,"cube =", i**3)

print("---------------------")


sum = 0

for i in range(1, 101):
    sum = sum + i

print("Sum =", sum)

print("------------------")

count = 0

for i in range(1, 51):
    if i % 3 == 0:
        count += 1

print("Count =", count)

print("--------------------")

for i in range(10,0,-1):
    print(i)

print("---------------------")


text = "FutureBright"

for ch in text:
    if ch in "aeiouAEIOU":
        print(ch)

print("--------------------")


numbers = [25, 67, 12, 98, 45]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print("Largest number =", largest)

print("-----------------------")


marks = [45, 78, 90, 34, 88, 51]

count = 0

for mark in marks:
    if mark > 50:
        count += 1

print("Count =", count)

print("-----------------------")