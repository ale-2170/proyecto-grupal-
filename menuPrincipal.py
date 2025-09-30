#esta libreria es solo para usar la funcion de limpiar pantalla
import os
#importe el archivo donde esta las conexiones a la bbdd y las funciones
from conexiondtbase import *

#esta es la funcion producto q llamaremos desde el menu principal en la opcione 1.producto
def producto():
     while True:
           
            os.system('cls')
            print("Bienvenido al apartado de productos. Puedes realizar las siguientes acciones:\n")
            print("1. Agregar productos")
            print("2. Ver todos los productos")
            print("3. Eliminar un productos")
            print("4. Editar informacion de un producto")
            print("5. Volver al menu anterior")
            elije = int( input("Elije el numero de su opcion. "))
            #opcion 1
            if elije == 1:
                 while True:
                      os.system('cls')
                      _nombre = input("Ingrese nombre del producto: ")
                      _precio = input("Ingrese precio del producto: ")
                      _añovencimiento = input("Ingrese año de vencimiento de este producto: ")
#llamamos la funcion agregar_producto desde el archivo conexiondtbase la cual ara la sentencias sql
                      agregar_producto(_nombre, _precio, _añovencimiento)
                      print("¡producto agregada con éxito!\n")
                      salir = input("¿Desea agregar otro producto? Escriba 'si' o 'no': ")
                      if salir == "no":
                           break
            #opcion 2
            elif elije == 2:
                while True:
                     os.system('cls')
#llamamos la funcion ver_producto desde el archivo conexiondtbase la cual ara la sentencias sql
                     ver_producto()
                     boton = int(input("presione '1' para vover")) 
                     if boton == 1:
                      break 
            #opcion 3         
            elif elije == 3:
                 while True:
                      os.system('cls')
                      id_producto = int(input("Ingrese el ID del producto que deseas eliminar: "))
#llamamos la funcion eliminar_producto desde el archivo conexiondtbase la cual ara la sentencias sql                      
                      eliminar_producto(id_producto)
                      print("¡Producto eliminad con éxito!\n")
                      salir = input("¿Desea eliminar otro producto? Escriba 'si' o 'no': ")
                      if salir == "no":
                         break
            #opcion 4          
            elif elije == 4:
                 while True:
                      os.system('cls')
                      id_producto = int(input("Ingrese el ID del producto que deseas editar: "))
                      nombre = input("Ingrese nuevo nombre del producto: ")
                      precio = input("Ingrese el nuevo Precio del producto: ")
                      añovencimiento = input("Ingrese el nuevo año de vencida del producto: ")
#llamamos la funcion editar_producto desde el archivo conexiondtbase la cual ara la sentencias sql                      
                      editar_producto(id_producto, nombre, precio, añovencimiento)
                      print("¡Producto editado con éxito!\n")
                      salir = input("¿Desea actualizar otro producto? Escriba 'si' o 'no': ")
                      if salir == "no":
                         break
            #opcion 5          
            elif elije == 5:
                break

#esta es la funcion cliente q llamaremos desde el menu principal en la opcione 2.cliente            
def cliente():
     os.system('cls')
     print("Bienvenido al apartado de clientes. Puedes realizar las siguientes acciones:")
     while True:
            os.system('cls')
            print("1. Agregar cliente")
            print("2. ver todos los clientes")
            print("3. Eliminar un cliente")
            print("4. Editar informacion del cliente")
            print("5. Volver al menu anterior")
            elije = int( input("Elija el número de su opción: "))
            #opcion 1
            if elije == 1:
                 while True:
                      os.system('cls')
                      print("Bienvenido a nuestro centro compra-venta, por favor de llenar el sigueinte formulario para registrarse.\n") 
                      _nombre = input("Por favor, ingrese su nombre ")
                      _correo = input("Por favor ingrese su correo ")
                      _telefono = int(input("Por favor ingrese su numero de telefono "))
#llamamos la funcion agregar_cliente desde el archivo conexiondtbase la cual ara la sentencias sql                      
                      agregar_cliente(_nombre, _correo, _telefono)
                      print("¡Cliente ingresado exitosamente!\n")
                      salir = input("¿Desea agregar otro cliente? Escriba 'si' o 'no': ")
                      if salir == "no":
                         break
            #opcion 2          
            elif elije == 2:
                while True:
                    os.system('cls')
#llamamos la funcion ver_producto desde el archivo conexiondtbase la cual ara la sentencias sql                    
                    ver_clientes()
                    boton = int(input("presione '1' para vover. ")) 
                    if boton == 1:
                        break
            #opcion 3        
            elif elije == 3:
                 while True:
                     os.system('cls')
                     id_cliente = int(input("ingrese el ID del cliente que desea eliminar "))
#llamamos la funcion eliminar_cliente desde el archivo conexiondtbase la cual ara la sentencias sql                       
                     eliminar_cliente(id_cliente)
                     print("¡Cliente eliminado con éxito!\n")
                     salir = input("¿Desea agregar otro cliente? Escriba 'si' o 'no': ")
                     if salir == "no":
                         break
            #opcion 4         
            elif elije == 4:
                 while True:
                      os.system('cls')
                      idCliente = int(input("Ingrese el ID del cliente q desea actualizar "))
                      nombre = input("Ingrese el nuevo nombre del cliente: ")
                      correo = input("Ingrese el nuevo correo del cliente: ")
                      telefono = int(input("Ingrese el nuevo teléfono del cliente: "))
#llamamos la funcion editar_cliente desde el archivo conexiondtbase la cual ara la sentencias sql                        
                      editar_cliente(idCliente, nombre, correo, telefono)
                      print("¡Cliente editado con éxito!\n")
                      salir = input("¿Desea actualizar otro cliente? Escriba 'si' o 'no': ")
                      if salir == "no":
                         break
            #opcion 5          
            elif elije == 5:
                break

def factura():
     os.system('cls')
     print("Bienvenido al sistema de facturación. Verificaremos si está registrado como cliente.\n")
     _nombre = input("Ingrese su nombre, (podra ver los productos si ya esta registrado en el sistema ): ")
     while validar_cliente(_nombre):
         os.system('cls')
         print(f"Bienvenido {_nombre}. A continuación, se le mostrarán los productos disponibles.")
         ver_producto()
         opcion = int(input("Elija el número del producto que desea comprar: "))
         os.system('cls')
         generate_Factura(opcion)
         salir = int(input("Precione el numero '1' para salir... "))
         if salir == 1:
           break
         
 
#Este es el menu principal desde donde se llamaran las subfunciones correspondiente a cada opcion, y es la primera en presentarce                
while True:
    os.system('cls')
    print("\nBienvenido al sistema de compraventa de sus SERVIDORES. :)\n")    
    print("Seleccione la opción deseada:")
    print("1. Producto")
    print("2. Cliente")
    print("3. Factura")
    print("4. Salir")
    
    opcion = int(input("ingrese el numero aqui. "))

    if opcion == 1:
        producto()#llamamos a la funcion productos que contiene su crud

    elif opcion == 2:
        cliente()#llamamos a la funcion cliente que contiene su crud
    elif opcion == 3:
        factura()#llamamos a la funcion factura que contiene la operacion de facturar
    else:
        break

os.system('cls')
print("Grasias por su visita.")