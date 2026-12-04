#Dictionary in python - key-value pair, mutable, unordered

#Example: {"name": "Niranjan Vaddi"}
         # name --> key
         # value --> Niranjan Vaddi
dict1 = {
    "firstName": "Niranjan",
    "lastName": "Vaddi",
    "age": 35,
    "company": "Capgemini",
    "city": "Hyderabad",
    "contact": "9176543210"
}

print("p1: ",dict1["firstName"])

dict1["firstName"] = "Mithila Rani"
dict1["age"] = 5

print("p2: ",dict1)

dict1["contact"] = "8467987690" #adding new property to dictionary
print(dict1)

dict1.pop("contact") # removing contact property
print("p3: ",dict1)

dict1.popitem() #removes the last item of dictionary
print("p4: ",dict1)

print("p5: ",dict1.keys()) # returns only keys
print("p6: ",dict1.values()) # returns only values

print("p7: ",dict1.items()) #