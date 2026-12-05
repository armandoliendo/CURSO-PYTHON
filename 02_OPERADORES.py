#OPERADORES ARITMETICOS

print(3 + 4)
print(3 - 4)
print(3 * 4)
print(3 / 4)
print(10 % 3) #modulo: hace la division pero te entrega el resto
print(10 // 3) #floor division: divide y luego te entrega solo la parte entera sin decimales
print(2 ** 3) #exponencial

print ('Hola' + ' Python') #con texto solo funciona el "+"
print ('Hola' * 5) #el '*' hace que se repitan el texto por el numero o el resultado de la operacion que se coloque (siempre numero entero)

#OPERADORES COMPARATIVOS

print (3 > 4)
print (3 >= 4)
print (3 < 4)
print (3 <= 4)
print (3 == 4)
print (3 != 4)

#si se usa con texto hace una comparacion alfabetica teniendo en cuenta mayusculas y minusculas

#la funcion len se usa para contar los caracteres
print (len('hola')) 

#OPERADORES LOGICOS
print (3 > 4 and 'hola' > 'python')
print (3 > 4 or 'hola' > 'python')
print (3 < 4 and 'hola' < 'python')
print (3 < 4 or 'hola' < 'python')
print (3 < 4 and 'hola' > 'python')
print (3 < 4 or 'hola' > 'python')

print (not (3 > 4))