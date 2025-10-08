

# Tipos de datos en Python
# PRIMITIVOS
# numericos
entero = 10 # integer int
entero2  = 10
flotante = 10.5 # float

# Cadenas de texto
cadena = "Hola, Mundo!" # string str
# en otro lenguajes el str es una lista de caracteres
caracter = 'A' # str (no hay tipo char en Python)

# booleanos
verdadero = True # bool
falso = False # bool

# inmutables
print(id(entero))

print(id(entero2))

# ARREGLOS (listas, tuplas, sets, diccionarios)
# BASICOS
# Array -> es de longitud fija y todos los elementos son del mismo tipo
# listas (arreglos) -> es de longitud variable y puede tener elementos de distintos tipos
lista_vacia = [] # Comienza en la posicion 0, es de longitud variable y puede tener elementos de distintos tipos
print(lista_vacia)
lista_vacia.append(1)
print(lista_vacia)
lista_vacia.append(3.01+1*10**-9)
print(lista_vacia)

# tuplas
tupla = (1, (2.5,2), "Hola") # es inmutable, mantiene el orden y permite elementos de distintos tipos y repetidos
print(tupla)
#tupla[0] = 10 # Error, no se puede modificar una tupla

# Sets (conjuntos) -> mutables
conjunto = {1, 2, 3, 3, 1} # no mantiene el orden, no permite elementos repetidos
# REVISAR QUE ES UN HASHTABLE
print(conjunto)
conjunto.add(4)
print(conjunto)

# diccionarios
# la llave debe ser inmutable (str, int, float, tupla)
# el valor puede ser de cualquier tipo
# no mantiene el orden (antes de Python 3.7)
# no permite llaves repetidas
# es mas rapido para busquedas que una lista
diccionario = {
    "llave1": "valor1",
}


# Lista de lista
lista = []
lista_de_listas = [[1,(1,3),{1,2,3}]]
print(lista_de_listas)

print(type('10.5')) # PYTHON -> str (no hay char) para C es char
#print('10.5'+1) # PYTHON -> str (no hay char) para C es char
