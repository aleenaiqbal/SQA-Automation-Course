Age=input("Enter Age:")
Country=input("Enter Country:")


if Age<="18":
    print("Registration denied: You must be at least 18 years old")

elif Age>="18" and (Country!="USA" and Country!="Canada"):

    print("Registration denied: Service is only available in USA and Canada")

elif Age>="18" and (Country=="USA" or Country=="Canada"):
    print("Registration Successful")



