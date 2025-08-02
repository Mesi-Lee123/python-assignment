#initialize interger number one
print("Please enter the first number")

# input() function : it accepts input values from the user
first_number = input()

# getting the oparation
print("Please enter the oparation")

# getting the oparation value
oparation = input()

#getting the second number
print("please enter the second number")

#getting the second value
second_number=input()

#getting results
results = int(first_number),oparation,int(second_number)

if oparation == "*":
  print("the result for ",first_number,oparation,second_number," is : ",int(first_number) * int(second_number))
elif oparation == "+":
  print("the result for ",first_number,oparation,second_number," is : ",int(first_number) + int(second_number))
elif oparation == "-":
  print("the result for ",first_number,oparation,second_number," is : ",int(first_number) - int(second_number))
elif oparation == "/":
  print("the result for ",first_number,oparation,second_number," is : ",int(first_number) / int(second_number))


