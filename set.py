#set
car={"mustang","bmw","valar","swift","mclaren","supra","aston martin","G63","phantom"}
for i in car:
    print(i)

# dictinary

print(type(car))
car={}
car["name"]="mustang"
car["company"]="ford"
car["model"]="GT"
# print(car)

# get()
print(car.get("name"))

# keys()

print(car.keys())

# values

print(car.values())

# items()

print(car.items())

# update()

car.update({"name":"g63"})
car.update({"company":"benz"})
car.update({"model":"brabus"})
print(car)

for i in car:
    print(i,car[i])

for i in car.keys():
    print(i)

for i in car.values():
    print(i)

for i,j in car.items():
    print(i," ",j)