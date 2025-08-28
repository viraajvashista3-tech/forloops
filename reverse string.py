string = input("What word would you like me to reverse? :")
string2 = ""
for i in string:
    string2 = i + string2
print("Your original word was:" ,string)
print("Now it is:" ,string2)