

edad: int = "10"
print(edad)
print(type(edad))
if type(edad) == int:
    # no todo es blanco no todo es gris
    if edad < 12:
        print("es niño")
    elif edad < 18:
        print("es adolescente")
    elif edad < 30:
        print("es adulto joven")
    elif edad < 65:
        print("es adulto mayor")
    else:
        print("es anciano")
else:
    print("papi, le metiste un string")

# version2 del codigo anterior
if type(edad) is not int or type(edad) is float:
    print(f"papi, le metiste un {type(edad)}")
    
elif edad < 0:
    print("edad no puede ser negativa")
elif edad > 110:
    print("edad no puede ser mayor a 110")
else:
    if edad < 12:
        print("es niño")
    elif edad < 18:
        print("es adolescente")
    elif edad < 30:
        print("es adulto joven")
    elif edad < 65:
        print("es adulto mayor")
    else:
        print("es anciano")

if isinstance(edad, int):
    if edad < 12:
        print("es niño")
    else:
        print("es anciano")

if "holi" != "holi2":
    print("no son iguales")

# Cuidado con las estructuras
# python pasa los objetos por referencia y no por valor
# si modifico un objeto, se modifica en todas las variables que apuntan a ese objeto
dict1 = {"a":1, "b":2}
print(id(dict1))
dict2 = {"b":2, "a":1}
# print(id(dict2))
dict3 = dict1
print(id(dict3))
dict4 = dict3
print(id(dict4))
print(dict4)
# al modificar dict4, se modifica dict1 y dict3 ya que tienen la misma referencia en memoria
dict4["a"] = 10
print(id(dict4))
print(dict4)
if dict1 == dict2:
    print("son iguales")

if dict1 is dict3:
    print("son el mismo objeto en memoria")

print("DICT1:", dict1)