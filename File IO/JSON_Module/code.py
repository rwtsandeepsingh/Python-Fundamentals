import json

f = open("data.json", "r")

json_str = f.read()

print(json_str);
print(type(json_str))

py_obj = json.loads(json_str);

print(py_obj); 
print(type(py_obj)); 

f.close();