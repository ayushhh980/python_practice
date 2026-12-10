dic = {
    "name" : "Ayush",
    "Age" : 19
}
print(dic)

dic["name"] = "Raj"
print(dic["name"])


student = {
    "name" : "Ayush",
    "subject" : {
        "math" : 100,
        "guj" : 99
    }
}

print(student["subject"]["math"])

print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))

new_dic= {"age" : 20}
student.update(new_dic)
print(student)