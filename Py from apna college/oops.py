class Student:
   college_name = "GU"  # class attribute.
   def __init__(self,name,marks):  # constractor
      self.name = name  # object attribute
      self.mark = marks # object attribute
      print("adding new students in our database...")
   def hello(self):
      print("Hello",s1.name)
   def get_marks(self):
      return self.mark    

s1 = Student("Sandeep",98)
s1.hello() 
print(s1.get_marks())
     

 
# s1 =Student("Sandeep",98)
# print(s1.name,s1.mark,s1.college_name)
# s2 =Student("Deepak",89)
# print(s2.name,s2.mark,s2.college_name)
# class Car:
#    color = "Black"
# c1 = Car()
# print(c1.color)  

 