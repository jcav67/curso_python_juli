""" Clase de bucles en Python """
# bucle for
# for variable in iterable -> range, lista, tupla, set, diccionario, str
# java -> for(int i=0; i<10; i++) -> for(int i=5; i<100; i+=5)
for variable in range(5): # range(inicio, fin, paso)
    print(variable)

# for i in range(5, 100, 5):
#     print(i)
# for each -> for(variable : iterable)
for caracter in "Hola Mundo":
    print(caracter)

lista = [10, 23, 32, 4, 65]
for elemento in lista:
    print(elemento)
for elemento in (10, 23, 32, 4, 65):
    print(elemento)

dictionario = {"a":1, "b":2, "c":3}
for llave in dictionario: # por defecto itera sobre las llaves
    print(llave)

for llave, valor in dictionario.items(): # items() devuelve una lista de tuplas (llave, valor)
    print(f"llave: {llave}, valor: {valor}")


# bucle while
# while puede ser infinito, depende de una condicion

# while True:
#     print("bucle infinito")
edad = 10
while edad < 18:
    print("No puede pasar")
    edad += 1 # edad = edad + 1


for i in range(10):
    print(i)
    i = 0
    print(i)

# break -> termina el bucle
# continue -> salta a la siguiente iteracion
edad = 5
while True:
    print(edad)
    if edad == 10:
        print("puede pasar")
        break
    edad = edad + 1
    print("nueva edad", edad)

for elem in lista:
    if elem % 2 != 0:
        print("es impar", elem)
        continue # salta a la siguiente iteracion
        # el continue hace que el codigo que este abajo no se ejecute
    print("es par", elem)

for elem in lista:
    if elem == 23:
        print("encontre el 23")
        continue
    if elem == 10:
        print("encontre el 10")
        continue
    print("no es ni 10 ni 23", elem)