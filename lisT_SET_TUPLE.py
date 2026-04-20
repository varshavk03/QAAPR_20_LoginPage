my_list = [10,20,30,20]
print("List:", my_list)

my_set = {10,20,30,20}
print("Set:", my_set)

my_tuple = (10,20,30,20)
print("Tuple:", my_tuple)

List2 = list(my_tuple)
List2[1] = 25
List2[3] = 50
tuple2 = tuple(List2)
print("List2:", List2)
print("tuple2:", tuple2)

my_set = {10,20,30,20}
print("Set:", my_set)
my_set.add(40)
print("Set:", my_set)

my_set1 = {10,20,30,40}
my_set1.discard(40)
print("Set1:", my_set1)

my_set2 = {10,20,30,40}
my_set2.remove(40)
print("Set2:", my_set2)

myset3 = {10,20,30,40}
#myset3.remove(50)
print("Set3:", myset3)

myset4 = {10,20,30,40}
myset4.discard(50)
print("Set4:", myset4)

nums = [1,2,3,4,5]
nums.pop()
print("nums:", nums)

nums2 = [1,2,3,4,5]
nums2.remove(2)
print("nums2:", nums2)

nums3 = [1,2,3,4,5]
a = nums3[2:4]
print("a:",a)

nums3 = [1,2,3,4,5]
b = nums3[:3]
print("b",b)

nums3 = [1,2,3,4,5]
c = nums3[:-1]
print("c",c)

nums3 = [1,2,3,4,5]
d = nums3[-1:]
print("d",d)

s = "hello"
rev = s[::-1]
print("rev:",rev)