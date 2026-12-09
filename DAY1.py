#DAY 1
print("1.Student Information Display")
print("Pushya")
print("21")
print("B.Tech")
print("Malineni Lakshmaiah Women's Engineering College")
print("Karamchedu")
print("---------------------------------------------")
print("2.Student Marks Calculator")
Student="Pushya"
sub1=int(input("subject1:"))
sub2=int(input("subject2:"))
sub3=int(input("subject3:"))
sub4=int(input("subject4:"))
sub5=int(input("subject5:"))
print("subject1:",sub1)
print("subject2:",sub2)
print("subject3:",sub3)
print("subject4:",sub4)
print("subject5:",sub5)
total_marks=sub1+sub2+sub3+sub4+sub5
print("Total marks:",total_marks)
avg=total_marks/5
print("Average:",avg)
print("----------------------------------------------")
print("3.Personal Profile Generator")
name=input("Name:")
age=int(input("Age:"))
qualification=input("Qualification:")
email=input("Mail:")
contact=input("Contact:")
print("Name is:",name)
print("Age:",age)
print("Qualification:",qualification)
print("Mail:",email)
print("Contact:",contact)
print("----------------------------------------------")
print("4.Shopping Bill Generator")
item1=input("Item 1:")
item1_quantity=int(input("Quantity:"))
item1_price=int(input("Price:"))
item1_cost=item1_quantity*item1_price
print("First item cost:",item1_cost)

item2=input("Item 2:")
item2_quantity=int(input("Quantity:"))
item2_price=int(input("Price:"))
item2_cost=item2_quantity*item2_price
print("Second item cost:",item2_cost)

item3=input("Item 3:")
item3_quantity=int(input("Quantity:"))
item3_price=int(input("Price:"))
item3_cost=item3_quantity*item3_price
print("Third item cost:",item3_cost)

item4=input("Item 4:")
item4_quantity=int(input("Quantity:"))
item4_price=int(input("Price:"))
item4_cost=item4_quantity*item4_price
print("Fourth item cost:",item4_cost)

item5=input("Item 5:")
item5_quantity=int(input("Quantity:"))
item5_price=int(input("Price:"))
item5_cost=item5_quantity*item5_price
print("Fifth item cost:",item5_cost)

total=item1_cost+item2_cost+item3_cost+item4_cost+item5_cost
print("Total cost:",total)
print("----------------------------------------------")
print("5.Employee Salary Calculator")
emp_id=input("Employee Id:")
name=input("Employee name:")
department=input("Department:")
basic_salary=int(input("Basic salary:"))
hra=basic_salary*0.20
da=basic_salary*0.10
gross=basic_salary+hra+da
print("Employee Id:",emp_id)
print("Employee Name:",name)
print("Department",department)
print("HRA",hra)
print("DA",da)
print("Gross Salary",gross)
print("----------------------------------------------")
print("6.Procedural vs Object-Oriented Programming")
def calculate_area(length,breadth):
  return length*breadth
length=float(input("Length:"))
breadth=float(input("Breadth:"))
area=calculate_area(length,breadth)
print("Area of Rectangle:",area)
print("----------------------------------------------")








