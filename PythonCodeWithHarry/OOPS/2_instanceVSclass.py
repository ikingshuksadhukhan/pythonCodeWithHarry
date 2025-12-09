class employee:
    language="python"
    salary=1000

a=employee() ##instance (object)
b=employee()

a.language="Bengali" ##instance(object) attribute
b.language="english"

print(a.salary,a.language)
print(b.salary,b.language)

##instance attribute take preference over class attribute during assignment and retrieval(get).