# n = int(input("enter number : "))

# for i in range(1,n+1):
#     print("*" * i)



# n = int(input("enter number : "))
# fact = 1

# for i in range(1,n+1):
#     fact *= i
# print(fact)


# str = input("enter a string")
# count = 0

# for i in str:
#     if(i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u'):
#         count += 1
# print(count)


num = 69
count = 0
n = int(input("enter number "))
count += 1
///
while n != num:
    
    if(n>num):
        print("too high")
    elif(n<num):
        print("too low")
    n = int(input("enter number again"))
    count += 1
else:
        print("number matched" , count)
