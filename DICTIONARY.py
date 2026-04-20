my_dict = {"name" : "karthik", "age":10}
print(my_dict)
my_dict["city"] = "chennai"
my_dict["state"] = "TN"
print(my_dict)

d = {"name" : "karthik", "age":10, "city": "chennai", "State":"TN"}
for key, value in d.items():
    print(key, value)

print("items",d.items())

d1 = {"a":1}
d2 = {"b":2}

d1.update(d2)
print(d1)

d = {"name" : "karthik", "age":10, "city": "chennai", "State":"TN"}
for key in d.items():
    print("key",key)

d = {"name" : "karthik", "age":10, "city": "chennai", "State":"TN"}
for value in d.items():
    print("value",value)

d = {"name" : "karthik", "age":10, "city": "chennai", "State":"TN"}
for key in d.keys():
    print("key",key)

d = {"name" : "karthik", "age":10, "city": "chennai", "State":"TN"}
for value in d.values():
    print("value",value)

#to access values
print(d["city"]) #if no key present then throws ley error
print(d.get("city"))  #if no key is present then return none
