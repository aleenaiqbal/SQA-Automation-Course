name = ["Ali","Ahmed","Ariba","Aleena","Hello World","Hamna"]
print(name[0])
print(name[1])
print(len(name))

print(name[2:5])

#Append
name.append("Orange")
print(name)


name1=input("Enter your name: ")
name.append(name1)
print(name)

#Remove Item
name.remove("Aleena")
print(name)

#Remove through Index
name.pop(0)
print(name)


#sort
name.sort()
print(name)


#reverse
name.reverse()
print(name)


#List Input
user1=[]
u_name=input("Enter your name: ")
u_age=input("Enter your age: ")
num=input("Enter your number: ")

user1.append(u_name)
user1.append(u_age)
user1.append(num)
print(user1)


user2=[]
u_name2=input("Enter your name: ")
u_age2=input("Enter your age: ")
num2=input("Enter your number: ")

user2.append(u_name2)
user2.append(u_age2)
user2.append(num2)
print(user2)

user3=[]
u_name3=input("Enter your name: ")
u_age3=input("Enter your age: ")
num3=input("Enter your number: ")

user3.append(u_name3)
user3.append(u_age3)
user3.append(num3)
print(user3)





#Swap
a=20
b=10
