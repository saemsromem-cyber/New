
# numbers = [8,4,5,6,3,10]
# print(min(numbers))
# print(max(numbers))
# numbers = [8,4,5,6,3,10]
# max = numbers[0]
# for i in range(len(numbers)):
#     if numbers[i] > max:
#         max = numbers[i]
# print(max)
# numbers = [8,4,5,6,3,10]
# min = numbers[0]
# for i in range(len(numbers)):
#     if numbers[i] < min:
#         min = numbers[i]
# print(min)     
# students = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
# for i in range (len(students)):
#     if students[i] == "David":
#         print(i)
# students = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
# for i in range (len(students)):
#    if students[i] == "Eve":
#        print(i)
# students = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
# students.pop(3)
# print(students)
# students = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
# students.pop(3)
# print(students)
# students.pop(4)
# print(students)
# students = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
# students.append("Bopha")
# print(students)
# students = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Hannah", "Ivy", "Jack"]
# students[1] = "Bopha"
# print(students)
# studentsScore = [90, 38, 78, 92]
# sum =0
# for i in range(len(studentsScore)):
#     sum += studentsScore[i] 
# average = sum / len(studentsScore)
# print("average score: ", average)
# studentsScore = [90, 38, 78, 92, 47, 95, 80, 82, 49, 89]
# count = 0
# for i in range (len(studentsScore)):
#     if studentsScore[i] < 50:
#         count += 1
# print("number of students fail : ",count)
# studentsScore = [90, 38, 78, 92, 47, 95, 80, 82, 49, 89]
# highScore = studentsScore[0]
# for i in range(len(studentsScore)):
#     if studentsScore[i] > highScore:
#         highScore = studentsScore[0]
# print(highScore)
# studentsScore = [90, 38, 78, 92, 47, 95, 80, 82, 49, 89]
# lowestScore = studentsScore[0]
# for n in range(len(studentsScore)):
#     if studentsScore[n] < lowestScore:
#         lowestScore = studentsScore[n]
# print(lowestScore)

# studentsScore = [90, 38, 78, 92, 47, 95, 80, 82, 49, 89]
# for i in range (len(studentsScore)):
#     if studentsScore[i] < 50:
       
#         studentsScore[i] = 50
#     print("score of students: ",studentsScore[i])
# numbers = [1, 2, 3, 4, 5]
# numbers.append(6)
# print(numbers)
# numbers = [1, 2, 3, 4, 5]
# for i in range(len(numbers)):
#     print(numbers[-i-1])
# numbers = [1, 2, 3, 4, 5]
# lastIndex = len(numbers) - 1
# print(numbers[lastIndex-0])
# print(numbers[lastIndex-1])
# print(numbers[lastIndex-2])
# print(numbers[lastIndex-3])
# print(numbers[lastIndex-4])
# numbers = [1, 2, 3, 4, 5]
# lastIndex = len(numbers) - 1
# for i in range(len(numbers)):
#     print(numbers[lastIndex-i])
# numbers = [1, 2, 3, 4, 5]
# lastIndex = len(numbers) - 1
# newArray = []
# for i in range(len(numbers)):
#    newArray.append(numbers[lastIndex-i])
# print(newArray)
# even = []
# odd = []
# for n in range(10):
#     if n % 2 == 0:
#        even.append(n)
#     else:
#         odd.append(n)
# print(even)
# print(odd)
# number1 = []
# number2 = []
# number3 = []
# for x in range(10):
#     if x > 2 and x < 8:
#         number1.append(x)
#     if x > 0 and x < 6:
#         number2.append(x)
#     if x < 5:
#         number3.append(10-x)
# print(number1)
# print(number2)
# print(number3)


# i = 0
# while i < 5:
#     print(i)       
#     i += 1

# isFind = False
# while not isFind:
#     print("hello")

# isFind = False
# while not isFind:
#     n = int(input("Enter a number: "))
#     if n == 5:
#         isFind = True
#         print("you found the number 5!")
#     else:
#         print("Try again!")
# isFind = True
# while  isFind:
#     n = int(input("Enter a number: "))
#     if n == 5:
#         isFind = False
#         print("you found the number 5!")
#     else:
#         print("Try again!")
# isFind = True
# while  isFind:
#     n = int(input("Enter a number: "))
#     if n % 2 == 0:
#         isFind = False
#         print("you found the number even!")
#     else:
#         print("Try again!")
# isFind = True
# while  isFind:
#     n = int(input("Enter a number: "))
#     if n  > 10:
#         isFind = False
#         print("you found the number odd!")
#     else:
#         print("Try again!")
# isFind =False
# while not isFind:
#     name = input("Enter the name: ")
#     if name == 'Em':
#         isFind = True
#         print("you found the your name!")
#     else:
#         print("Try again!")
# isFind = False
# while not isFind:
#     name = input("Enter the name: ")
#     password = input("enter your password: ")
#     if name == 'Em' :
#         if password == '2342':
#             isFind = True
#         else:
#             print("wrong password")       
#     else:
#         print("wrong name")
# isFind = False
# while not isFind:
#     name = input("Enter the name: ")
#     password = input("enter your password: ")
#     if name == 'Em' and password == 'q123':
#         print("login succes")
#         isFind = True
#     elif name != "Em":
#             print("wrong name")       
#     else:
#         print("wrong password")
# isFind = False
# attempts = 0

# while not isFind:
#     name = input("Enter the name: ")
#     password = input("Enter your password: ")

#     if name == 'Em' and password == 'q123':
#         print("Login success")
#         isFind = True
#     else:
#         attempts += 1
#         print("Wrong name or password")
        
#         if attempts >= 3:
#             print("Too many attempts. Program stopped.")
#             break
# isFind =True
# attempts =0
# while attempts <3:
#      username = input("Enter your name:")   
#      password = input("Enter your password:")
#      if username == "admin" and password == "12@dmin":
#         print("login successful!")
#         isFind= False
#      else:
#          attempts += 1
#          print("wrong password")
# if attempts >=3:
#  print("Too many attempts. Program stopped.")

# i = 0
# total = 0
# while i <= 9:
#     total += i
#     i = i + 1
# print(total)
# number = 10
# if number >= 10:
#     number = 168
# if number <= 30:
#     number = 500
# print(number)
# total = 0
# count = 0

# for i in range(20):
#     if i % 2 == 0:
#         total += i
#         count += 1
# average = total / count
# print("Average:", average)
# review
# number = [2,9,2,3,7]
# max = number[0]
# for i in range(len(number)):
#     if number[i] > max:
#         max = number[i]
# print(max)
# for i in range(1, 6):
#     print(i)
# i = 1
# while i <= 5:
#     print(i)
#     i += 1
# number = [1,2,3,4,5,6]
# for i in range(len(number)):
#     if number[i] % 2 == 0:
#         print("even number",number[i])
# number = [1,2,3,4,5,6]
# for i in number:
#     if i % 2 == 0:
#         print("evennumber",i)
# number = [2,4,9,1,6]
# max = number[0]
# for n in range(len(number)):
#     if number[n] > max:
#         max = number[n]
# print(max)

# new
# number = 5
# total = 0
# for n in range(1,number +1):
#     total += n
# print(total)
# count = 0
# for n in range(1,21):
#     if n % 2 == 0:
#         count += n
# print(count)
# number = 3
# for i in range(1,11):
#     print(number,i,"=",number*i)
# number = 2
# for i in range(1,5):
#     print(number*i) 

# total =0
# counter = 0
# for n in range(20):
#     if n % 2 == 0 and n != 0:
#         total += n
#         counter += 1
# print(total/counter) 
# total =0

# for n in range(100):
#     if n % 2 == 1:
#         total += 1
# print(total)  

# self study
# text = " Hello Baby"
# reverseText = ""
# for i in range(1, len(text) + 1):
#     reverseText += text[-i]
# print(reverseText)

# arr = [5, 7, 8, 4, 3]
# indexOfOdd = []
# for i in range(len(arr)):
#     indexOfOdd.append(i)
# print(indexOfOdd)
# arr = [1,2,3,4,5,6]
# average = 0
# sum = 0
# for n in arr:
#     sum += n
# average = sum / len(arr)
# print(average)
# arr = [2,2,2,2,2]
# isFound = False
# for i in range(len(arr) - 1):
#     if arr[i] == 2 and not isFound:
#         arr[i] = 0
#         arr[i + 1] = 1
#         isFound = True
# print(arr)
# i = 1
# while i <= 5:
#     print(i)
#     i += 1
# number = [1,2,3,4,5]
# for i in number:
#      print(i)
# x = 2
# y = '3'
# print(x*y)
# a= [10,5,8]
# print(a[-1])
# x = 5
# if x == "5":
#     print('yes')
# else:
#     print('no')
# c= 0
# while c <2:
#     c += 1
# print(c)

# print(type(10.5))

# colors = ['r', 'g']
# print(len(colors))

# Qize

# number = [1,3,4,2,9,2]
# for i in number:
#     print(i)
# number = [1,3,4,2,9,2]
# sum = 0
# for n in (number):
#     sum += n
# print(sum)

# number = [1,3,4,2,9,2]
# average = 0
# count = 0
# for n in number:
#     average += n
#     count += 1
# print(average/count)

# number = [1,3,4,2,9,2]
# maximum = number[0]
# for n in range (len(number)):
#     if number[n] > maximum:
#         maximum = number[n]
# print(maximum)
#របៀបទី២
# numbers = [1, 3, 4, 2, 9,2]
# maximum=max(numbers)
# print("maximum", maximum)

# number = [1,3,4,2,9,2]
# countOdd = 0
# for n in range(len(number)):
#     if n % 2 == 1:
#         countOdd += 1
# print(countOdd)

# number = [1,3,4,2,9,2]
# Lastindex = len(number) - 1
# for n in range(len(number)):
#     print(number[Lastindex - n]) 

# បញ្រ្ចាស់តម្លៃ
# Numbers = [1, 3, 4, 2, 9, 2]
# Numbers.reverse()
# print("Reverse:", Numbers)
#របៀបទី២
# number = [ 1,3,4,2,9,2]
# newArray = []
# Lastindex = len(number) - 1
# for i in range (len(number)):
#     newArray.append(number[Lastindex - i])
# print(newArray)

# Algarithm
# arr = [3, 7, 2, 9]
# target = 2

# for x in arr:
#     if x == target:
#         print("Found")
  
# age = [10,18,30,50,15,68]
# for n in age:
#     print(n)

# age = [10,18,30,50,15,68]
# youngest = age[0]
# for n in range(len(age)):
#     if age[n] < youngest:
#         youngest = age[n]
# print(youngest)

# age = [10,18,30,50,15,68]
# oldest = age[0]
# for n in range (len(age)):
#     if age[n] > oldest:
#         oldest = age[n]
# print(oldest)

# age = [10,18,30,50,15,68]
# average = 0
# count = 0
# for b in age:
#     average += b
#     count += 1
# print(average/count)

# age = [10,18,30,50,15,68]
# newAge = []
# lastindex = len(age) - 1
# for i in range (len(age)):
#     newAge.append(age[lastindex - i])
# print(newAge)

# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# for v in fruits:
#     print(v)

# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# count = 0
# for c in fruits:
#     if c == "banana":
#         count += 1
# print(count)

# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# for x in range (len(fruits)):
#     if fruits[x] == "apple":
#         print(x)

# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# for x in range (len(fruits)):
#     if fruits[x] == "jackfruit":
#         index = x
# fruits.pop(index)
# print(fruits)


#how to add new value in list
# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# fruits.append("papaya")
# print(fruits)

#how to replace
# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# for i in range(len(fruits)):
#     if fruits[i] == "banana":
#         fruits[i] = "durian"
# print(fruits)
#how 2
# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# fruits = ["durian" if x == "banana" else x for x in fruits]
# print(fruits)

#count how many unique fruits
# fruits = ["banana", "coconut", "mango", "banana", "banana", "apple", "jackfruit", "orange"]
# unique_fruits = []
# for z in fruits:
#     if z not in unique_fruits:
#         unique_fruits.append(z)
# print(len(unique_fruits))

#New day
# stock = ["pen", "book", "ruler", "toy"]
# for items in stock:
#     print(items)
# stock = ["pen", "book", "ruler", "toy"]
# for items in range(len(stock)): 
#     if stock[items] == "ruler":
#         print(items)
# stock = ["pen", "book", "ruler", "toy"]
# for b in range (len(stock)):
#     if stock[b] == "toy":
#         stock.pop(b)
#         print(stock)
# stock = ["pen", "book", "ruler", "toy"]
# stock.append("table")
# print(stock)
# stock = ["pen", "book", "ruler", "toy"]
# for b in range(len(stock)):
#     if stock[b] == "pen" or stock[b] == "book":
#         stock[b] = "study materails"
# print(stock)
# stock = ["pen", "book", "ruler", "toy"]
# count = 0
# for b in stock:
#     if b == "book":
#         count += "book".count("o")
#         print(count)
#How 2
# stock = ["pen", "book", "ruler", "toy"] 
# count = 0
# for product in stock:
#     if product == "book":
#         for letter in product:
#             if letter == "o":
#                 count += 1
# print(count)     
        
        
# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# for n in salaries:
#    print("All Salaries",n) 

# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# sum = 0
# for b in salaries:
#     sum += b
# print(sum)

# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# average = 0
# count = 0
# for b in(salaries):
#     average += b
#     count += 1
# print(average/count)

# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# monthly_expense = 0
# for salary in salaries:
#     monthly_expense += salary
# yearly_expense = (monthly_expense * 12) / len(salaries)
# print(yearly_expense,"$")

# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# highestSalaries = salaries[0]
# lowestSalaries = salaries[0]
# for salary in salaries:
#     if salary > highestSalaries:
#         highestSalaries = salary
#     if salary <  lowestSalaries:
#         lowestSalaries = salary
# print(highestSalaries,"$")
# print(lowestSalaries,"$")

#calculate how much salary each emplyee recieve aftertax deduction based on cambodia salary tax
# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# rate = 4000
# for salary in salaries:
#     salary_riel = salary * rate
#     tax_rate = 0
#     if salary_riel <= 1300000:
#         tax_rate = 0
#     elif salary_riel <= 2000000:
#         tax_rate = 0.05
#     elif salary_riel <= 8500000:
#         tax_rate = 0.10
#     elif salary_riel <= 12500000:
#         tax_rate = 0.15
#     else:
#         tax_rate = 0.20
#     tax = salary_riel * tax_rate
#     final_salary = salary_riel - tax
#     print(final_salary , "៛")

# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# rate = 4000

# for salary in salaries:
#     salary_riel = salary * rate
#     tax_rate = 0

#     if salary_riel <= 1300000:
#         tax_rate = 0
#     elif salary_riel <= 2000000:
#         tax_rate = 0.05
#     elif salary_riel <= 8500000:
#         tax_rate = 0.10
#     elif salary_riel <= 12500000:
#         tax_rate = 0.15
#     else:
#         tax_rate = 0.20

#     tax = salary_riel * tax_rate
#     final_salary_riel = salary_riel - tax

#     # convert back to dollar
#     final_salary_dollar = final_salary_riel / rate

#     print("$", final_salary_dollar)

# salaries = [200.0, 350.0, 250.0, 400.0, 500.0, 650.0, 1000.0, 750.0]
# for salary in salaries:
#     if salary <= 325:
#         tax_rate = 0
#     elif salary <= 500:
#         tax_rate = 0.05
#     elif salary <= 2125:
#         tax_rate = 0.10
#     elif salary <= 3125:
#         tax_rate = 0.15
#     else:
#         tax_rate = 0.20
#     tax = salary * tax_rate
#     final_salary = salary - tax
#     print("$", final_salary)

#display student ages
# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# for i in range(len(students)):
#     print(students[i], ages[i], "years old")

#
# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# index = 0
# oldest = ages[0]
# for i in range(len(ages)):
#     if ages[i] > oldest:
#         oldest = ages[i]
#         index = i
# print("oldest students: ", students[index], oldest)
 

# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# index = 0
# old = ages[0]
# for n in range(len(ages)):
#     if ages[n] == 18:
#         print(students[n],ages[n])

# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60] 
# for i in range(len(ages)):
#     if ages[i] == 18:
#         print(students[i], ages[i])


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# for h in range(len(ages)):
#     if ages[h] >= 18 and ages[h] <= 35:
#         print(students[h],ages[h])
 

# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# provinces = ['Battambang', 'Banteay Mean Chey', 'Phnom Penh', 'Kandal', 'Phnom Penh']
# for i in range (len(students)):
#     print(students[i],ages[i],provinces[i]) 


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# provinces = ['Battambang', 'Banteay Mean Chey', 'Phnom Penh', 'Kandal', 'Phnom Penh']
# counter = 0
# for i in range (len(students)):
#     if provinces[i] == "Phnom Penh":
#         counter += 1
# print(counter)


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey']
# ages = [10, 30, 18, 70, 60]
# provinces = ['Battambang', 'Banteay Mean Chey', 'Phnom Penh', 'Kandal', 'Phnom Penh']
# for i in range(len(students)):
#     if provinces[i] == "Banteay Mean Chey":
#         print(students[i], "From", provinces[i])


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey', 'chompa']
# classes = ['A', 'C', 'A', 'C', 'C', 'B']
# scores = [50, 45, 80, 90, 30, 49]
# for i in range(len(students)):
#     print(students[i],"From",classes[i],"got the score:", scores[i])


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey', 'chompa']
# classes = ['A', 'C', 'A', 'C', 'C', 'B']
# scores = [50, 45, 80, 90, 30, 49]
# counter = 0
# for i in range (len(students)):
#     if classes[i] == "C":
#         counter += 1
# print("students from class C:",counter)


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey', 'chompa']
# classes = ['A', 'C', 'A', 'C', 'C', 'B']
# scores = [50, 45, 80, 90, 30, 49]
# counter = 0
# for i in range(len(students)):
#     if scores[i] < 50:
#         counter += 1
# print("students are fail in exam:",counter)


# students = ['dara', 'bopha', 'romdul', 'kolab', 'chompey', 'chompa']
# classes = ['A', 'C', 'A', 'C', 'C', 'B']
# scores = [50, 45, 80, 90, 30, 49]
# counter = 0
# for i in range (len(students)):
#     if classes[i] == "C" and scores[i] < 50:
#         counter += 1
# print("many class C fail are:",counter)


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# for i in range(len(employees)):
#     print(employees[i],departments[i],salaries[i])


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# highest = salaries[0]
# index = 0
# for i in range(len(employees)):
#     if salaries[i] > highest:
#         highest = salaries[i]
#         index = i
# print(employees[index],highest)


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# low_salaries = salaries[0]
# for i in range(len(employees)):
#     if salaries[i] < low_salaries:
#         low_salaries = salaries[i]
# print(low_salaries)


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# counter = 0
# for i in range(len(employees)):
#     counter += 1
# print(counter)


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# for i in range(len(employees)):
#     if departments[i] == "HR":
#         print(employees[i],departments[i])


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# for i in range(len(employees)):
#     if departments[i] == "IT":
#         print(employees[i],departments[i])


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# average = 0
# count = 0
# for i in range(len(salaries)):
#     average += i
#     count += 1
# print((average*12)/count)


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# for i in range(len(salaries)):
#     if salaries[i] > 500:
#         print(employees[i],salaries[i])


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# counter = 0
# for i in range(len(salaries)):
#     if salaries[i] < 400:
#         counter +=1
# print(counter)


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# for i in range (len(departments)):
#     if salaries[i] > 400 and departments[i] == "HR":
#         print(employees[i])


# employees = ['sokha', 'vanna', 'kanha', 'sreypov', 'visal', 'davy']
# departments = ['IT', 'HR', 'Finance', 'IT', 'Marketing', 'HR']
# salaries = [500, 350, 700, 450, 300, 650]
# for i in range (len(employees)):
#     if salaries[i] >= 300 and salaries[i] <= 600:
#         print(employees[i],salaries[i])
 

# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# for i in range (len(products)):
#     print(products[i],categories[i],prices[i])   


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# themostexpensive = prices[0]
# index = 0
# for i in range (len(prices)):
#     if prices[i] > themostexpensive:
#         themostexpensive = prices[i]
#         index = i
# print(products[index],themostexpensive)


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# cheapest = prices[0]
# index = 0
# for i in range (len(prices)):
#     if prices[i] < cheapest:
#         cheapest = prices[i]
#         index = i
# print(products[index],cheapest)


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# counter = 0
# for i in range (len(categories)):
#     if categories[i] == "Accessories":
#        counter += 1
# print(counter)
    

# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# for i in range (len(categories)):
#     if categories[i] == "Electronics":
#         print(products[i])    


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# total = 0
# for n in prices:
#     total += n
# print(total) 


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# costmore = prices[0]
# for i in range(len(prices)):
#     if  prices[i] > 100:
#         print(products[i],prices[i])


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# costless = prices[0]
# counter = 0
# for i in range(len(prices)):
#     if prices[i] < 50:
#         counter += 1
# print(counter)


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# for i in range (len(prices)):
#     if categories[i] == "Electronics" and prices[i] > 200:
#         print(products[i],"in",categories[i],prices[i])


# products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Speaker', 'Printer']
# categories = ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio', 'Office']
# prices = [1200, 25, 45, 300, 80, 150]
# for i in range (len(prices)):
#     if prices[i] >= 50 and prices[i] <= 500:
#         print(products[i],prices[i])


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# highest_rating = ratings[0]
# index = 0
# for i in range (len(movies)):
#     if ratings[i] > highest_rating:
#         highest_rating = ratings[i]
#         index = i
#         print(movies[index],highest_rating)


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# low_rating = ratings[0]
# index = 0
# for i in range(len(ratings)):
#     if ratings[i] < low_rating:
#         low_rating = ratings[i]
#         index = i
# print(movies[index],low_rating)

# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# counter = 0
# for i in range (len(movies)):
#     if genres[i] == "Action":
#         counter += 1
# print(counter)


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# for i in range (len(movies)):
#     if genres[i] == "Drama":
#         print(movies[i])


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# average = 0
# count = 0
# for i in range(len(ratings)):
#     average += i
#     count += 1
# print(average/count)


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# for i in range (len(movies)):
#     if ratings[i] < 8.0:
#         print(movies[i])


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# for i in range (len(movies)):
#     if ratings[i] > 8.5:
#         print(movies[i])


# movies = ['Avatar', 'Titanic', 'Inception', 'Frozen', 'Avengers', 'Joker']
# genres = ['Action', 'Romance', 'Sci-Fi', 'Animation', 'Action', 'Drama']
# ratings = [8.5, 7.9, 9.0, 7.5, 8.8, 8.3]
# for i in range (len(movies)):
#     if ratings[i] >= 7.5 or ratings[i] <= 9.0:
#         print(movies[i])
