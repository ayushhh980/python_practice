# i = 1
# while i <= 100:
#     print(i)
#     i = i+1


# i = 100
# while i >=1:
#     print(i)
#     i = i-1

# n = int(input("enter number"))
# i = 1
# while i <= 10:
#     print(n," * 1 = " , n*i)
#     i = i+1


# list = [1,4,9,16,25,36,49,64,81,100]

# index = 0 
# while index < len(list):
#     print(list[index])
#     index = index+1 


# tuple = (1,4,9,16,25,36,49,64,81,100)

# i = 0
# x = int(input("enter any number"))
# while i <= len(tuple)-1:
#     if(tuple[i] == x):
#         print("number matched")
#     i+=1

# print("not matched")


# i = 1
# while i<=5:
#     print(i)
#     if(i == 4):
#         break
#     i += 1


# i = 1
# while i <= 5: 
#     if(i == 3):
#         i+=1
#         continue
#     print(i)
#     i+=1


# list = ["apple","mango","carrot"]

# for i in list:
#     print(i)
# else:
#     print("work done")


# list = [1,4,9,16,25,36,49,64,81,100]

# for i in list:
#     print(i)

tuple = (1,4,9,16,25,36,49,64,81,100)

x = int(input("enter the number : "))

for i in tuple:
    if(i == x):
        print("number found",x)
        break
else:
    print("not found")