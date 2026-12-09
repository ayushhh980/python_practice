# list = [1,2,3,2,43,5]
# print(list)

# print(len(list))
# print(list[2:4])

# list.append(4)
# print(list)


# list.sort()
# print(list)

# list.sort(reverse=True)
# print(list)

# list.reverse()
# print(list)

# list.insert(2,"ayush")
# print(list)

# list.remove(2)
# print(list)

# list.pop(2)
# print(list)

movies = []
m1 = input("enter name m1: ")
m2 = input("enter name m2: ")
m3 = input("enter name m3: ")

movies.append(m1)
movies.append(m2)
movies.append(m3)
print(movies)


list = [1,3,4,2]
list1 = list.copy() 
list1.reverse()

if(list1 == list):
    print("palindrome")
else:
    print("not a palindrome")
