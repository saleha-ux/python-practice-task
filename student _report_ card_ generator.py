from numpy import average


print("Welcome to the report card generator program\n")
student_name=input("enter student's name: ")
student_class=input("enter student's class:")

subjects =["maths","english","science","hindi","history"]

marks={}

for item in subjects:
      score =int(input(f"enter marks for {item}:"))
      marks[item] = score 

total_marks=sum(marks.values())
average_marks= total_marks/ len(subjects)

#Assign grades basing on avverage
if average_marks >=90:
      grade="A+"
elif average_marks >=80:
      grade="A"
elif average_marks >=70:
      grade="B"
elif average_marks >=60:
      grade="C"
elif average_marks >=50:
      grade="D"
else:
      grade="F"

#Dispaly the report card
print("\nReport Card")

print(f"Name ; {student_name}")
print(f"Class: {student_class}")
print("\nSubjects Marks :")

##acees the mark from the dictionary
for item,score in marks.items():
      print(f"{item}: {score}")
print(f"Total Marks :{total_marks}")
print(f"Average Marks:{average_marks}")
print(f"Grade:{grade}")