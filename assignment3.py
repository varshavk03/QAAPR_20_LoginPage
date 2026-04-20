list1 = [2,4,5,6,7,3,8]
c= max(list1)
print(c)
d=[]
for item in list1:
    if item<c:
        d.append(item)
print(d)
e=max(d)
print(e)

lst = [5, 2, 9, 1]
lst.sort()
print(lst[-2])

