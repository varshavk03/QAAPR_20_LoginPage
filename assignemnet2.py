
a = []
a = input("enter data")
b = a.split()
print(b)
c=list(set(b))
print(c)

list1 = ['mango', 'apple', 'banana', 'mango', 'orange', 'grapes', 'watermelon', 'grapes']

unique = []
for item in list1:
    if item not in unique:
        unique.append(item)

print(unique)