print("1.Using sum() and len()")
l=[20,40,30,50,70]
print("Marks list:",l)
print("First subject mark:",l[0])
print("Last subject mark:",l[-1])
print("Total marks:",sum(l))
print("Average marks:",sum(l)/len(l))
print("Highest mark:",max(l))
print("Lowest mark:",min(l))
print("-------------------------------")
print("2.List Indexing and Slicing")
l=[2,5,3,7,9,6,4,1,8,15]
print("List:",l)
print("Length:",len(l))
print("First five elements:",l[:5])
print("Last five elements:",l[-5:])
print("Index 2 to index 6:",l[2:7])
print("Reverse:",l[::-1])
print("Even index:",l[::2])
print("Odd index:",l[1::2])
print("-------------------------------")
print("3.List Operations")
l1=['Python','C','Java','R','Ruby']
l2=['Php','Dotnet','C++','C sharp','Javascript']
combine=l1+l2
print("Joined list:",combine)
print("Repeat first list 3 times:",l1*3)
print("Checking python:",'Python' in combine)
print("Total number of elements:",len(combine))
l1[1]='HTML'
print("Updating element:",l1[1])
print("List1:",l1)
print("List2:",l2)
print("-------------------------------")
print("4.Shopping Cart Management")
cart=['Milk','Bread','Eggs','Apples','Rice']
print("Initial list:",cart)
cart.append('Chips')
cart.append('Biscuits')
print("After adding two products:",cart)
cart.remove('Eggs')
print("After removing a product:",cart)
cart[3]='Oranges'
print("After updating the existing element:",cart)
cart.insert(3,"Sugar")
print("After inserting a element:",cart)
print("Final cart:",cart)
print("Total number of products:",len(cart))
print("-------------------------------")
print("5.Number Sorting and Filtering System")
l=[]
for i in range(10):
  n=int(input("Number:"))
  l.append(n)
print("Original List:",l)
asc=l.copy()
asc.sort()
print("Ascending order:",asc)

desc=asc.copy()
desc.reverse()
print("Descending order:",desc)

even=[]
odd=[]
for n in l:
  if n%2==0:
    even.append(n)
  else:
    odd.append(n)
print("All even numbers:",even)
print("All odd numbers:",odd)
print("Second smallest number:",asc[1:2])
print("Second largest number:",desc[1:2])
print("-------------------------------")
print("6.Duplicate Removal Application")
n=int(input("Enter no of values:"))
l=[]
for i in range(n):
  val=int(input("Number:"))
  l.append(val)
print("Original list:",l)
unique=[]
duplicates=[]
for x in l:
  if x not in unique:
    unique.append(x)
  else:
    if x not in duplicates:
      duplicates.append(x)
print("Duplicate:",duplicates)
print("Unique:",unique)
print("Total number of unique elements:",len(unique))
