print("Assingment_4")

print("-------")

marks = [78, 56, 89, 91, 45, 62, 98]

for mark in marks:
    print(mark)

    
print("------------")

marks = [78, 56, 89, 91, 45, 62, 98]

total = 0

for mark in marks:
    total += mark

print("Total Marks =", total)

print("---------------------")

marks = [78, 56, 89, 91, 45, 62, 98]

total = 0

for mark in marks:
    total += mark

average = total / len(marks)

print("Average Marks =", average)

print("----------------------------")

marks = [78, 56, 89, 91, 45, 62, 98]

count = 0

for mark in marks:
    if mark > 75:
        count += 1

print("Students Above 75 =", count)

print("-------------------------------")

marks = [78, 56, 89, 91, 45, 62, 98]

for mark in marks:
    if mark % 2 == 0:
        print(mark)

        
print("-------------------------------")


marks = [78, 56, 89, 91, 45, 62, 98]

for mark in marks:
    if mark % 2 != 0:
        print(mark)

                
print("-------------------------------")

marks = [78, 56, 89, 91, 45, 62, 98]

highest = marks[0]

for mark in marks:
    if mark > highest:
        highest = mark

print("Highest Mark =", highest)

                
print("-------------")

marks = [78, 56, 89, 91, 45, 62, 98]

lowest = marks[0]

for mark in marks:
    if mark < lowest:
        lowest = mark

print("Lowest Mark =", lowest)

print("--------------------")

marks = [78, 56, 89, 91, 45, 62, 98]

count = 0

for mark in marks:
    if mark < 50:
        count += 1

print("Marks Below 50 =", count)

print("---------------------------")

marks = [78, 56, 89, 91, 45, 62, 98]

for mark in marks:
    if mark >= 90:
        grade = "A"
    elif mark >= 75:
        grade = "B"
    elif mark >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print(mark, "->", grade)

    print("------------------------------------")