# Q1 Write a Python program to create a list of integers and print its elements--------->
num=["10","20","30","40","50"]
print(num)

#Q2 Write a program to find the sum and average of all elements in a list------->
num=[10,20,30,40,50]
total=sum(num)
average=total//len(num)
print("Total of sum is :",total)
print("Average element is :",average)

#Q3 Write a program to find the largest and smallest element in a list------->
num=[10,20,30,40,50,90]
print(max(num))
print(min(num))

#Q4 Write a Python program to count the number of elements in a list without using len()------->
numbers=[10,20,30,40,50,60,70]
count=0
for i in numbers:
    count+=1

print("Total elements :",count)

#Q5 Write a program to check if an element exists in a list---------->
numbers=[10,20,30,40,50,60,70]

num=int(input("Enter a number:"))
if num in numbers:
    print("Found")
else:
    print("Not Found")

#Q6 Write a program to sort a list in ascending and descending order---------->
fruits = ["pineaplle", "banana", "cherry","mango","guava","carrot"]

fruits.sort()
print(fruits)


fruits.sort(reverse=True)
print(fruits)

#Q7 Write a program to merge two lists----------------->
num1=[1,2,3,4,5]
num2=[6,7,8,9,0]
merge=num1+num2
print(merge)

#Q8 Write a program to ask the user to enter names of their 3 favourite movies &store them in a list------------->
movies=[]
mov1=input("enter 1st movie :")
mov2=input("enter 2nd movie :")
mov3=input("enter 3rd movie :")

movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)

#Q9 Write a program to convert a list into a tuple---------->
numbers=[1,2,3,4,5,6]
newtuple=tuple(numbers)
print(newtuple)
print(type(newtuple))

#------------------------------------------Tuple-----------------------------------------------------

#Q10 Write a Python program to create a tuple and print its elements--------------------->
numbers=(1,2,3,4,5,6,7)
print(numbers)

#Q11 Write a program to find the length of a tuple------------------------>
numbers=(1,2,3,4,5,6,7)
print(len(numbers))

#Q12 Write a program to find the maximum and minimum element in a tuple---------->
numbers=(10,20,30,40,50,60,70)

print(max(numbers))
print(min(numbers))

#Q13 Write a program to convert a tuple into a list---------->
numbers=(11,12,13,14,15,16,17)
newlist=list(numbers)
print(newlist)
print(type(newlist))

#Q14 Write a program to check if an element exists in a tuple------------>
numbers=(10,20,30,40,50)
num=int(input("Enter a number:"))

if num in numbers:
    print("found")
else :
    print("not found")

#Q15 Write a program to count occurrences of an element in a tuple------------->
numbers=(1,2,3,4,5,5,6,7)
results=numbers.count(5)
print(results)

#Q16 Write a program to slice a tuple and display the result---------------->
numbers=(10,20,30,40,50,60)
results=numbers[1:3]
print(results)

#Q17 Write a program to merge two tuples----------------------->
numbers1 = (1, 2, 3, 4, 5)
numbers2 = (6, 7, 8, 9, 10)
print(numbers1+numbers2)

#Q18 Write a Python program to sort a tuple-------------->
fruits = ["Pineapple","Banana","Apple","Orange","Guava","Papaya","Watermelon"]
fruits.sort()
print(fruits)

#Q19 Write a program to find the index of an element in a tuple---------->
numbers=(1,2,3,4,5,6,7)
results=numbers.index(5)
print(results)













