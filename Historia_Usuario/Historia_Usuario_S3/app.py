#THIS IS THE MAIN DOCUMENT OF THE INVENTORY SYSTEM

# 1. IMPORT LIBRARIES
import csv
import servicios as sv
import archivos as ar

# 2. IMPORT THE INVENTORY DATA FROM 'archivo.csv'

inventario =[]

# try/except is used to avoid "file not found" errors
try:  
    separador =','
    with open("Historia_Usuario_S3/inventario.csv", encoding= "utf-8") as archivo:
        next(archivo)
        for i in archivo:
            i= i.rstrip("\n")
            colum = i.split(separador)
            if len(colum)>1 and colum[0]!='Nombre': # This block is used to avoid loading lines that don't contain any information
                    inventario.append({"Nombre": colum[0], "Precio": float(colum[1]), "Cantidad": int(colum[2])})
except FileNotFoundError:
    # This block creates a file with the headers 'Nombre, Precio, Cantidad' if the file does not exist.
    with open("Historia_Usuario_S3/inventario.csv", "w",newline="") as archivo: 
        escri = csv.writer(archivo)
        escri.writerow(['Nombre','Precio','Cantidad'])

# 3. CREATING THE MAIN MENU

# 3.1 Definition of the function for displaying the main menu
def menu():
    o1, o2, o3, o4, o5, o6, o7, o8, o9= '1. Agregar Producto', '2. Mostrar Inventario', '3. Buscar Producto', '4. Actualizar Producto', '5. Eliminar Producto', '6. Estadisticas', '7. Guardar Cambios Inventario', '8. Cargar Inventario', '9. Salir'
    print('--------------------------------------------')
    print('♦♦♦ BIENVENIDO AL SISTEMA DE INVENTARIOS ♦♦♦')
    print('--------------------------------------------\nMENÚ PRINCIPAL: ')
    print(f"{o1}\n{o2}\n{o3}\n{o4}\n{o5}\n{o6}\n{o7}\n{o8}\n{o9}")

# 3.2  Loop to ask for a menu option and execute the operation based on the selection
# It validates if the number entered is an integer between 1 and 9, and asks for a correct value if the user enters an invalid one.
while True:
    menu()
    
    #This block is to validate the user enters an integer number
    while True: 
        try:
            opcion= abs(int(input('Seleccione la acción que desea realizar: ')))
            break
        except ValueError:
            print('¡ERROR! Porfavor inserte una opción correcta (1-9)')
    
    # This block display the function depending on the option selected
    # Option 1: Add new product
    if opcion == 1:
        sv.agregar_producto(inventario)
        print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
    
    # Option 2: Show all elements of inventory
    elif opcion == 2:
        #The block validates if the inventory has data; if not, it gives the user the option to add a new product.
        if len(inventario)!=0: 
            sv.mostrar_inventario(inventario)
        else:
            pre= input('►El inventario esta Vacio◄\n¿Desea agregar un producto? (Si): ').lower()
            if pre=='si':
                sv.agregar_producto(inventario)
                print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
    
    # Option 3: search for a specific product
    elif opcion == 3:
        #The block validates if the inventory has data; if not, it gives the user the option to add a new product.
        if len(inventario)!=0:
            sv.buscar_producto(inventario)
        else:
            pre= input('►El inventario esta Vacio◄\n¿Desea agregar un producto? (Si): ').lower()
            if pre=='si':
                sv.agregar_producto(inventario)
                print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
   
   # Option 4: update the information of a product
    elif opcion == 4:
        #The block validates if the inventory has data; if not, it gives the user the option to add a new product.
        if len(inventario)!=0:
            sv.actualizar_producto(inventario)
            print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
        else:
            pre= input('►El inventario esta Vacio◄\n¿Desea agregar un producto? (Si): ').lower()
            if pre=='si':
                sv.agregar_producto(inventario)
                print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
    
    # Option 5: delete an existing product
    elif opcion == 5:
        #The block validates if the inventory has data; if not, it gives the user the option to add a new product.
        if len(inventario)!=0:
            sv.eliminar_producto(inventario)
            print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
        else:
            pre= input('►El inventario esta Vacio◄\n¿Desea agregar un producto? (Si): ').lower()
            if pre=='si':
                sv.agregar_producto(inventario)
                print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')

    # Option 6: calculate basic stadistics
    elif opcion == 6:
        #The block validates if the inventory has data; if not, it gives the user the option to add a new product.
        if len(inventario)!=0:
            sv.calcular_estadisticas(inventario)
        else:
            pre= input('►El inventario esta Vacio◄\n¿Desea agregar un producto? (Si): ').lower()
            if pre=='si':
                sv.agregar_producto(inventario)
                print('►Recuerda guardar los cambios realizados seleccionando la opción 7 del menú principal◄')
    
    # Option 7: save the changes made to the inventory in the file 'inventario.csv'
    elif opcion == 7:
        ar.guardar_csv(inventario)
        
    # Option 8: Load the information of the file 'inventario.csv'
    elif opcion == 8:
        ar.cargar_csv()
        
    # Option 9: exit the program
    elif opcion == 9:
        print('▬▬▬▬▬▬¡Vuelve pronto!▬▬▬▬▬▬')
        break
    
    else:
        print('No tenemos esa opción! Introduce un valor correcto')
    
    #This block asks the user, after executing the function selected, whether they want to return to the main menu or exit the program.
    pregunta= input('¿Deseas volver la menu principal? (No): ').lower()
    if pregunta == 'no':
        print('▬▬▬▬▬▬¡Vuelve pronto!▬▬▬▬▬▬')
        break
