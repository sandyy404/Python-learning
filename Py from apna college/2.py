a = "Sandeep\t"
b = "Kumar\t"
c = "Pandey\t"
print(a + b + c)
a = "Sandeep\t"
b = "Kumar\t"
c = "Pandey"
sum = a + b + c 
print(sum)
a = "Sandeep"
print(len(a))
ch = a[5]
print(ch)
print(a[5])
print(a[2:len(a)])
print(a[:])
b = "Kalu"
print(b[-4:-1])
str = "I am an engineer."
print(str.endswith("er."))
str1 = "i am a Coder."
print(str1.capitalize())
str2 = "i am a Software Engineer."
str2 = str2.capitalize()
print(str2)
str = "I am going to Delhi with my friends"
print(str.find("Delhi"))
print(str.find("delhi"))
str = "He is coming from nepal to meet with his family and friend"
print(str.count('o'))

age = int(input("Enter the age "))
if(age>=18):
    print("You can vote")
else:
    print("You can't vote")
marks = int(input("Enter your marks:\t"))
print("Good. \nPlease wait for your grade")
if(marks>=90):
    print("Grade is A")
elif(90>marks>=80):
    print("Grade is B")
elif(80>marks>=70):
    print("Grade is C")
else:
    print("Grade is D")