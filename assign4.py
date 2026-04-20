list1 = ['mango', 'apple', 'banana', 'mango', 'orange', 'grapes', 'watermelon', 'grapes']

count_dict = {}
for item in list1:
    if item in count_dict:
        count_dict[item] += 1
    else:
        count_dict[item] = 1

print(count_dict)