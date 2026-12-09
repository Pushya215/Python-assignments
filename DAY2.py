print("1.Mathematical Operations Calculator")
a=int(input("First:"))
b=int(input("Second:"))
print("Addition:",a+b)
print("Subtarction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("Floor division:",a//b)
print("Modulus division:",a%b)
print("Exponential:",a**2)
print("------------------------------------")
print("2.Number Comparison Program")
a=int(input("First:"))
b=int(input("Second:"))
if a>b:
  print("a is greater than b")
elif a<b:
  print("a is less than b")
else:
  print("a is equal to b")
print("------------------------------------")
print("3.Assignment Operators Demonstration")
n=50
print("Initial value:")
n+=2
print("Addition assignment:",n)
n-=2
print("Subtraction assignment:",n)
n*=4
print("Multiplication assignment:",n)
n/=3
print("Division assignment:",n)
n//=5
print("Floor division assignment:",n)
n%=3
print("Modulus assignment:",n)
n**=2
print("Exponential assignment:",n)
print("------------------------------------")
print("4.Student Eligibility Checker ")
age=int(input("Age:"))
percentage=float(input("Percent:"))
income=int(input("Income:"))
if age>=18 and age<=25 and percentage>=85 and income<300000:
  print("Eligible for scholarship")
else:
  print("Not eligible for scholarship")
print("------------------------------------")
print("5. Membership Operators – Search Program")
l=[
  input("Lang1:"),
  input("Lang2:"),
  input("Lang3:"),
  input("Lang4:"),
  input("Lang5:")
  ]
search=input("Search:")
if search in l:
  print(f"{search} is available in list")
else:
  print(f"{search} is not available in list")
s=input("String:")
search2=input("Search:")
if search2 in s:
  print(f"{search2} is available in string")
if search2 not in s:
  print(f"{search2} is not available in string")
print("------------------------------------")
print("6.Identity Operators Demonstration")
list1=[10,20,30]
list2=[10,20,30]
print("List1:",list1,"id:",id(list1))
print("List2:",list2,"id:",id(list2))
print(list1==list2)
print(list1 is list2)
list3=list1
print("List3:",list3,"id:",id(list3))
print(list1==list3)
print(list1 is list3)
print("------------------------------------")
print("7.Job Eligibility Verification System ")
age=int(input("Age:"))
qual=input("Qualification:")
percent=float(input("Percentage:"))
exp=int(input("Experience:"))
skills=input("Skills:")
c1=age>=21
c2=qual=="Degree"
c3=percent>=60
c4=exp>=2 or skills=="yes"
eligible=c1 and c2 and c3 and c4
if eligible:
  print("Eligible for the job")
else:
  print("Not eligible for the job")
print("------------------------------------")
print("8.Bitwise Operations Calculator")
a=int(input("First:"))
b=int(input("Second:"))
print("Binary number of a:",bin(a))
print("Binary number of b:",bin(b))
print("Bitwise AND:",a&b)
print("Bitwise OR:",a|b)
print("Bitwise XOR:",a^b)
print("Bitwise NOT of a:",~a)
print("Bitwise NOT of b:",~b)
print("Left shift:",a<<2)
print("Right shift:",a>>2)
print("------------------------------------")
print("9.Even or Odd Without Modulus ")
n=int(input("Number:"))
if (n&1)==0:
  print("Even")
else:
  print("Odd")
if n>0 and n!=0:
  print("Positive")
elif n<0 and n!=0:
  print("Negative")
else:
  print("Zero")
print("------------------------------------")
print("10.ATM Transaction Validation System")
bal=float(input("Balance:"))
withdraw=float(input("Withdraw amount:"))
daily_with=float(input("Daily withdrawal amount:"))
min_transaction=int(input("Minimum transaction amount:"))
if withdraw>0 and withdraw<=bal and withdraw<=daily_with and withdraw%100==0:
  rem=bal-withdraw
  print("Transaction successful")
  print("Remaining balance:",rem)
else:
  print("Rejected: Invalid transaction.")
print("------------------------------------")



