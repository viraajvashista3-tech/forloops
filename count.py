#sentence = input("Give me a sentence: ")
#total = 1 
#for i in range(len(sentence)):
#    if (sentence[i] == " "):
#        total = total + 1
#print("The total number of words are:" ,total)

number = int(input("Choose a number: "))
for i in range(0,number+1):
    if i%2 == 0:
        print("The number is even")
        print(i)
    else:
        print("The number is odd")
        print(i)