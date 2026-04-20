str = " python is a language "
substr = "language"
a= str.find(substr)
b=(str.find(substr,0,2))
print(a,b)

lst = str.split('ho')
lst1 = str.split(substr)

str1 = str.lstrip()
str2 = str.rstrip()
str3 = str.strip()


print(lst)
print(lst1)
print(str1)
print(str2)
print(str3)


num = [1,2,3,4,5]
j = []
for i in num:
     if i%2 == 0:
        j.append(i)
     print(j)