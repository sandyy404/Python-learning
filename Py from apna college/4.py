info = {
    "key":"value",
    "name":"sandeep", 
    "age":19,
    "CGPA": 9.1,
    "marks":[98,96,89]
}
print(info)
print(type(info))
null_info={}
print(null_info) # empty dictionary
print(info["name"])   #access of value from key
print(info["age"])
print(info["marks"])

#nested dictionary
students={
    "key":"value",
    "name":"Sandeep",
    "subject":{
        "physics":98,
        "chemsitry":89,
        'math':90
    }
    }
print(students.keys()) #return all keys  
print(students.values()) # return all value  
print(students.get("name"))   # return the value according to key
print(students.pop("subject"))

print(students)
print(students["name"])
print(students["subject"])
print(students["subject"]["physics"])
 
 # Set = Collection of the unordered items # there will no access of list in set because set's element is immutable
a = {1,2,3,3,4,"Sandeep",94.4,("Happy","Mahesh")}
print(type(a))
null_set=set()
print(type(null_set))
a.add("Pandey")
a.remove(1)
a.clear()
a.pop()
print(a.pop()) # gives random value.
b={1,5,8,9}
print(a.union(b))
c={3,"Sandeep"}
print(a.intersection(c))
