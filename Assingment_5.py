print("Assingment_5")

print("-------------")

for i in range(4):          
    for j in range(4):    
        print("*", end=" ")
    print()             

print("-------------------")

for i in range(1,6):
    for j in range(i):
        print("*",end=" ")
    print()

print("-----------------------")

for i in range(5,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()


print("----------------------------")


for i in range(1, 5):          
    for j in range(1, i + 1): 
        print(j, end=" ")
    print()                   

print("=============================")

for i in range(1, 26):          
    for j in range(1, i + 1): 
        print(j, end=" ")
    print()                 


print("---------------------------") 


for i in range(1, 6):          
    for j in range(1, 6):     
        print(i * j, end="\t") 
    print()                   


print("========================")


shirts = ["Red", "Blue", "Black"]
pants = ["Jeans", "Formal"]

for shirt in shirts:
    for pant in pants:
        print(shirt, "-", pant)

print("========================")



for row in range(1, 4):         
    for seat in range(1, 6):   
        print(f"Row {row} Seat {seat}")

print("========================")


