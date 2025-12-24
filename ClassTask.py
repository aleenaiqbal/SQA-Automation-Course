user="y"
while user=="y":

    mark = int(input("Enter the mark:"))

    if mark >= 80:
        print("A")
    elif mark >= 60:
        print("B")
    else:
        print("C")

    user=input("Enter your choice: (y/n): ")
    if user == "n":
        print("THANK YOU")
        break






