#List
# store the marks of the students
marks = [86.6,69,78,33,98,83]
print(marks)
print(type(marks))   # the type of the marks is list
print(marks[3])   # we can access the elements of the list
print(len(marks))
marks[2]=90
print(marks[2])
print(marks[1:4])
marks.append(9)
print(marks)
marks.sort()
marks.sort(reverse=True)
marks.reverse()
marks.insert(3,0)
print(marks)
name = ['apple','app','approvel']
name.sort(reverse=True)
marks.remove(69)
marks.pop(4)
print(name)

# Tuple
tup = (4,6,2,5,7)
print(type(tup))
print(tup[1:4])
tup.index(5)
print(tup.index(5))
print(tup.count(6))



