print("SELECT YOUR RIDE: ")
print("Bike")
print("Car")
 
choice1=input("Enter your choice: ")
if (choice1=="Bike"):
    print("What type of bike?")
    print("Scooty")
    print("Scooter")

    choice2=input("Enter your choice 2:")
    if (choice2=="Scooty"):
      print("You have selected Scooty")
    else:
     print("You have selected Scooter")

elif(choice1=="Car"):
    print("What type of car?")
    print("Hatchback")
    print("Compact suv")
    choice3=input("Enter your choice 2:")
    if (choice3=="Hatchback"):
     print("You have selected Hatchback")
    else:
     print("You have selected Compact suv")


else:
    print("Invalid choice!!!!")