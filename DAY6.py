print("1.Student Information Management")
d={'id':4796,'name':'Pushya','age':21,'course':'Python','college':'Codegnan'}
print("Dictionary:",d)
print("Student id:",d['id'])
print("Student name:",d['name'])
print("Age:",d['age'])
print("Course:",d['course'])
print("College:",d['college'])
print("All keys:",d.keys())
print("All values:",d.values())
print("Total number of elements:",len(d))
print("-------------------------------------")
print("2.Dictionary operations")
d={
  "Python": "Guido van Rossum",
  "Java": "James Gosling",
  "C": "Dennis Ritchie",
  "JavaScript": "Brendan Eich",
  "Ruby": "Yukihiro Matsumoto"
}
print("Dictionary:",d)
print("Creator of python:",d['Python'])
d['Go']="Robert Griesemer"
print("After adding Go:",d)
d.update({'Ruby':'Matz'})
print("After updating:",d)
rem=d.pop("C")
print("After removing:",d)
del d["Ruby"]
print("After deleting Ruby:",d)
print("Python checking:","Python" in d)
print("Javascript checking:",'Javascript' not in d)
print("Final dictionary:",d)
print("-------------------------------------")
print("3.Dictionary Functions and Methods")
products = {
    "Laptop": 55000,
    "Mouse": 600,
    "Keyboard": 1200,
    "Headphones": 2000,
    "Webcam": 1800
}
print("Dictionary:",products)
print("Product names:",products.keys())
print("Prices:",products.values())
print("All key-value pairs:",products.items())
print("Number of products:",len(products))
things=products.copy()
things.clear()
print("Original dictionary:",products)
print("Copied dictionary after clear:",things)
print("-------------------------------------")
print("4.Employee Salary Management System")
d={
  "E101":25000,
  "E102":32000,
  "E103":28000,
  "E104":40000,
  "E105":22000
}
print("All employees:",d)
for eid,sal in d.items():
  print(eid,":",sal)
search=input("Id:")
res=d.get(search)
if res!=None:
  print("Salary found:",res)
else:
  print("Not found")
updated=input("Updated salary:")
if updated in d:
  new_sal=int(input("New salary:"))
  d.update({updated:new_sal})
  print("Updated")
else:
  print("ID not found")
  rem=input("ID to remove")
  if rem in d:
    d.pop(rem)
    print("Removed")
  else:
    print("ID not found")
  for eid in d:
    print(eid,":",d[eid])
  vals=d.values()
  print("Total salary:",sum(vals))
  print("Highest salary:",max(vals))
  print("Lowest salary:",min(vals))
print("-------------------------------------")
print("5.Word Frequency Counter")
text=input("Enter:")
words=text.lower().split()
freq={}
for w in words:
    freq[w]=freq.get(w,0)+1
print("Word Frequency:")
for k,v in freq.items():
    print(k,":",v)
top_word=max(freq,key=freq.get)
print("Most frequent word:",top_word)
print("Words appearing only once:")
for k,v in freq.items():
    if v==1:
        print(k)
print("-------------------------------------")

print("6.Product Inventory Management")
inv={"pen":20,"book":12,"pencil":3,"eraser":2}
inv["scale"]=15
inv.update({"pen":25})
search=input("Product: ")
if search in inv:
    print(search,"quantity:",inv.get(search))
else:
    print("Not found")
rem=input("Enter product to remove: ")
if rem in inv:
    inv.pop(rem)
print("All Products:")
for k,v in inv.items():
    print(k,":",v)
print("Products below 5:")
for k in inv.keys():
    if inv[k]<5:
        print(k,":",inv[k])
print("Total quantity:",sum(inv.values()))
