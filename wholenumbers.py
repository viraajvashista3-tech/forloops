numbers = int(input("Give me a list of numbers you want to add: "))

sum = 0

for i in range(1,numbers + 1):
    sum = sum + i
    print("The sum is:" ,sum)