# ''' question:1
# WAP to input 2 numbers and print their sum.
# '''

# a = int(input("Enter the first number(a):"))
# b = int(input("Enter the second number(b):"))
# print("a + b is :", a + b)


# ''' Question:2
# WAP to input side of a square and print its area.
# '''

# side = int(input("Enter the side of a square:"))
# print("The area of the square is :",side * side)

# ''' Question:3
# Wap to input 2 int number a and b True if a is greater than or equal to b. if not print falase.
# '''
# a = int(input("Enter the value of a :"))
# b = int(input("Enter the value of b:"))
# print(a>=b)
# ''' Question:4
#  WAP to input user's first name and print its length.
#  '''
# str = input("Enter the first name:")
# print(len(str))
# ''' Question:5
# WAP to find the occurence of '$' in a string.
# '''
# str = "Radha is very beautiful girl"
# print(str.count("e"))
# '''
# Question:6
# WAP to check if a numher entered by user us even or odd
# '''
# a = int(input("Enter the number"))
# if(a % 2 == 0):
#     print("a is an even number")
# else:
#     print("a is odd number")
# Question:7
'''
WAP to find greatest of 3 numbers entered by user
'''
# a = float(input("Enter the first number(a)"))
# b = float(input("Enter the second number(b)"))
# c = float(input("Enter the third number(c)"))
# if(a>b and a>c):
#     print("a is the greatest number among them")
# elif(b>a and b>c):
#     print("b is the greatest number among them")
# else:
#     print("c is the greatest number among them")

# Question:8
'''
WAP to check if a number is a multiple of 7 or not.
'''
# a = float(input("Enter the number(a)"))  # thoda issue a rha hai isme agar a float ho ja rha hai to phir result to else wala a rha hai
# if(a % 7 == 0.0):
#     print("The given number a is multiple of 7")
# else:
#     print("Enter number is not a multiple of 7")

#Question:9
'''Store following word meaning in a python dictionary
table:"a piece of furniture", "list of facts and figure".
cat:"a small animal".
'''
# store = {
#    "key":"value",
#    "cat":"a small animal",
#    "table":{
#       "a piece of furniture",
#       "list of fact and figure"
#    }
# }
# print(store)

#Question:10
'''You are given a list of subjects for students. Assume one classrooms are required for 1 subject. How many classrooms are needed by all students.
"python","java","c++,"python","javascript","java","python","java","c++","c".
'''
# subject = {
#    "python","java","c++","python","javascript","java","python","java","c++","c"
# }
# print(subject)
# print(len(subject))

#Question:11
'''WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary and add one by one . USe subject name as key and marks as value'''
marks = {}
# a = float(input("Enter the marks of subject Physics"))
# marks.update({"physics":a})
# b = float(input("Enter the marks of subject Chemistry"))
# marks.update({"chemistry":b})
# c = float(input("Enter the marks of subject Math"))
# marks.update({"math":c})
# print(marks)

#Question:12
'''Figure out a way to store 9 and 9.0 as seperate value in the set.
(You can take help of built-in data type) '''
# list=[9,9.0]
# tuple=(9,9.0)
# print(list)
# print(tuple)
# set = {9,"9.0"}
# set1 = {("float",9.0),("int",9)}
# print(set1)
# print(set)

#Question:13
'''Print number from 1 to 100'''
# i = 1
# while i<=100:
#    print(i)
#    i=i+1

#Question:14
'''Print number from 100 to 1'''
# i = 100
# while i>=1:
#    print(i)
#    i-=1

#Question:15
'''Print the multiplication table of a number n '''
# n = float(input("Enter the number for which multiplication is required"))
# i = 1
# while i<=10:
#    print(n*i)
#    i+=1

#Question:16
'''Print the element of the following list using a loop
[1,4,9,16,25,36,49,64,81,100]'''
# i = 1
# while i<=10:
#    print(i*i)
#    i+=1

#Question:17
'''Search for a number x in this tuple using loop
(1,4,9,16,25,36,49,64,81,100)'''









#Quetion:18
'''Print the element of the following list using for loop
[1,4,9,16,25,36,49,64,81,100]'''
# list =[1,4,9,16,25,36,49,64,81,100]
# for a in list:
#    print(a*a)

#Question:19
'''Print the number from 1 to 100 using range'''
# for a in range(0,101):
#    print(a)
   #Question:20
'''Print the number ffrom 100 to 1 using range'''
# for a in range(100,0,-1):
#       print (a)

# Question:21
'''Print the multiplication table of a number n'''
# n = float(input("Enter the number"))
# for a in range(1,11):
#    print (a*n)
#Question:22
'''WAP to find the sum of the first n number using while and for loop'''
# n = int(input("Enter the number"))
# sum_n=0
# i = 1
# while i<=n:
#    sum_n+=i
#    i+=1
#    print("The sum of first",n,"number is:",sum_n)
  

#For loop
# n = int(input("Enter the number"))
# sum_n=0
# for a in range(0, n+1):
#    sum_n+=a
#    print("The sum of first", n, "number is:",sum_n)
#Question:23
'''WAP to find the factorial of first n numbers using for and while loop'''
# n = int(input("Enter the number"))






#Question:24
'''WAF to print the length of a list'''
# list1=["salt","turmeric","corinder",'chilli']
# list2=["mumbai","delhi","noida","pune","barhni"]
# def print_length(list):
#    print(len(list))
# print_length(list1)
# print_length(list2)  

#Question:25
'''WAF to print the element of a list in a single line'''
# list1=["salt","turmeric","corinder",'chilli']
# list2=["mumbai","delhi","noida","pune","barhni"]
# def element_list(index):
#    print(index)
# element_list(list1[0:5])
# element_list(list2[0:3])
# def print_list(list):
#    for item in list:
#       print(item,end=" ")
# print_list(list1)
# print("\n")      
# print_list(list2)      

#Question:26
'''WAF to find the factorial of n'''
# def fact(n):
#    if n==0 or n==1:
#     return 1
#    else:
#      return n*fact(n-1)
# num = int(input("Enter the number"))   
# print("the factorial of",num,"is:",fact(num))   

#Question:27
'''WAF to vonvert USD to INR'''
# def USD_to_INR(USD):
#     INR = 85*USD
#     return INR
    
# dollar = float(input("Enter the amount in USD currency:"))

# print("The amount of USD dollar in indian currency is",USD_to_INR(dollar))

#Question:28
'''WAF that replace all occurances of "java" with "python" in practice.txt file '''
# with open("practice.txt","r") as f:
#    data = f.read()

# new_data = data.replace("Java","Python")
# print(new_data)

# with open("practice.txt","w")as f:
#    f.write(new_data)



#Question:29
'''Search if the word "learning" exists in the files or not'''
# f = open("practice.txt","r")
# data = f.read()
# a = "learning"
# if(data.find(a) !=-1):
#    print("Exist")
# else:
#    print("DNE")   

#Question:30
'''WAF to find in which line of the file does the word "learning" occur first. Print -1 if wird not found'''
# def check_for_line():
#    word = "learning"
#    data = True
#    line_no = 1
#    with open("practice.txt","r")as f:
#       while data:
#          data = f.readline()
#          if(word in data):
#             print(line_no)
#          line_no+=1
#    return -1        
# print(check_for_line())      

# count = 0
# with open("practice.txt","r")as f:
#    data = f.read()
#    nums = data.split(",")
#    for a in nums:
#       if(int(a)%2==0):
#          count+=1

# print(count)
            
#Question 
'''Crearte students class that takes name and marks of 3 subjects as arguments in constructor.
Then create method to print the average '''
class Student:
   def __init__(self,name,marks):
      self.name = name
      self.marks = marks
   def get_average(self):
      s = 0
      for a in self.marks:
         s +=a
         print(self.name,"the average marks is",s/3)

      
s1 = Student("Sandeep",[98,97,93])
s1.get_average()


     

     