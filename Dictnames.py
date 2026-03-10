name=[{"name":"Ajay","age":13},{"name":"Kiran","age":34},{"name":"Keerthi","age":28},{"name":"Zhagaran","age":1},{"name":"Dinesh","age":13}]
adult=list(filter(lambda p:p["age"]>=18,name))
adult_name=list(map(lambda p:p["name"],adult))
print(adult_name)