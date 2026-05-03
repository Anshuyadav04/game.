#rock scissor
# paper rock
# scissor rock
a = input("enter the choose person1 (1.rock,2.paper,3.scissor) = ")
b = input("enter the choose person2 (1.rock,2.paper,3.scissor) = ")

if a==b :
    print("tie")


elif a =="1" and b=="2":
    print("paper winner : a")

elif a =="2" and b=="1":
    print("paper winner : b")

elif a =="1" and b=="3":
    print("rock winner : a")

elif a =="3" and b=="1":
    print("rock winner : b")

elif a =="2" and b=="3":
    print("scissor winner : b")

elif a =="3" and b=="2":
    print("scissior winner : a")

else:
    print("invalid")