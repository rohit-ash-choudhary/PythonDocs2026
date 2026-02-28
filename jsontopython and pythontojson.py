import json

#python to json

z={"name":
"Rohit",
   "age" :25,
   "city":"delhi"}

y=["rOHIT",35,"DELHI","INDIA"]


with open("data.json",'w') as f:
    json.dump(z,f)


with open("data.json", "r") as f:
    data = json.load(f)


print(data)
