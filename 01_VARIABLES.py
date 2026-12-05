#EMPEZANDO CON VARIABLES

mi_str_variable = 'mi str variable'
print(mi_str_variable)

mi_int_variable = 32
print (mi_int_variable)

mi_int_a_str_variable = str(mi_int_variable) #La funcion str convierte cualquier variable a solo texto
print (mi_int_a_str_variable)
print (type(mi_int_a_str_variable))

mi_bool_variable = True
print(mi_bool_variable)

print (mi_str_variable, mi_int_variable, mi_int_a_str_variable, mi_bool_variable)

'''variables en una sola linea
solo con cuidado de no confundirse en el orden.
'''
name, surname, age, hight, weight = 'Armando', 'Liendo', 32, 1.78, 70
print ('Me llamo:', name, surname, 'Tengo:', age, 'años', 'Mido:', hight,'m ' ,'y peso:',weight,'KG')

'''uso de la funcion input 
mas que todo para interaccion con el usuario.
'''

name = input('What is your name: ')
age = input('How old are you? ')

print(name)
print(age)

'''aunque ya haya establecido el valor de la variable
mas adelante se puede cambiar como sucede anteriormente.
Ademas se le puede cambiar el "type" como en el siguiente ej.
'''
name = 32
age = "Armando"
print(name)
print(age)

help('keywords')