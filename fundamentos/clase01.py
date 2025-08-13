print('hola desde python')
edad = 25 #numerico
altura = 1.75 #flotante
bandera = True #boleeano
nombre = 'Edwin' #string

print(f'Mi Nombre es {nombre} mi altura es {altura} mi edad es {edad} y estoy vivo?{bandera}')

nombre = input('Cual es tu nombre? ')
altura = float(input('Cual es tu altura? '))
edad = int(input('Cual es tu edad? '))
bandera = bool(input('Estas vivo? (True/False)'))   
print(f'Mi Nombre es {nombre} mi altura es {altura} mi edad es {edad} y estoy vivo?{bandera}')