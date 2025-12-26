# USER STORY 2 - Interactive inventory

# 1. Inventory database (list)
inventario= [{'Nombre': 'libro', 'Precio': 50000, 'Cantidad': 21}, 
             {'Nombre': 'lampara', 'Precio': 120000, 'Cantidad': 12},
             {'Nombre': 'sarten', 'Precio': 80000, 'Cantidad': 15},
             {'Nombre': 'cepillo', 'Precio': 20000, 'Cantidad': 40}]

# 2. Definition of functions to perform the actions of the menu

# 2.1 Function to add a new product in the inventory

def agregar_producto():
    print('---------------------------\n♦ Adición de productos♦ \n---------------------------')
    def producto():   # This function asks the user the values: name, price and quantity of the product; and returns a dictionary with those values.
        nombre= input('Inserte el nombre del producto: ').lower()
        while True:   # While is used to ask the user for a value until it enters the correct type of value
            try:      # Try and except are used to validate that the type of data entered is correct
                precio = float(input('Inserte el precio del producto: '))
                break
            except ValueError:
                print('¡ERROR! Porfavor inserte un valor correcto (Número)')
        while True:   
            try:
                cantidad = int(input('Inserte la cantidad del producto: '))
                break
            except ValueError:
                print('¡ERROR! Porfavor inserte un valor correcto (Número entero)')
        producto = {'Nombre': nombre, 'Precio': precio, 'Cantidad': cantidad}
        return producto
    
    while True: #This block calls the function , which returns a dictionary and adds it to the inventory list. It also lets the user add as many products as they want.
        nuevoproducto= producto()
        inventario.append(nuevoproducto)
        print('Producto agregado exitosamente!')
        preguntar = input('¿Desea agregar otro producto? (Si/No): ').lower()
        if preguntar != "si":
            break

# 2.2 Function to show all the elements of the inventory

def mostrar_inventario():
    print('---------------------------\n♦ Productos en el inventario ♦\n---------------------------')
    for i in inventario: # for is used to go through all dictionaries in the inventory list and print them.
        print(f"Producto {inventario.index(i)+1}: Nombre: {i['Nombre']} || Precio: {i['Precio']} || Cantidad: {i['Cantidad']}" )

# 2.3 Function to calculate basic stadistics

def calcular_estadisticas():
    print('---------------------------\n♦ Estadisticas del inventario ♦\n---------------------------')
    # The first operation uses a for loop to go through the list and add the values of all the 'Cantidad' keys of the dictionaries.
    totalinv= 0
    for i in inventario:
        totalinv = totalinv + i['Cantidad']
    print(f"Cantidad de productos registrados en el inventario {totalinv}")
    
    # This operation uses a for loop to multiply the 'Cantidad' and 'Precio' values of each dictionary and sum them into a single variable.
    valorinv= 0
    for i in inventario:
        total = i["Precio"] * i['Cantidad']
        valorinv = valorinv + total
        
    print(f"Valor total del inventario: {valorinv} $COP")

# 3. Creation of selection menu

# 3.1 Definition of the function for displaying the main menu

def menu():
    o1, o2, o3, o4= '1. Agregar producto', '2. Mostrar inventario', '3. Calcular estadisticas', '4. Salir'
    print('--------------------------------------------')
    print('♦♦♦ BIENVENIDO AL SISTEMA DE INVENTARIOS ♦♦♦')
    print('--------------------------------------------\nMENÚ DE OPCIONES: ')
    print(f"{o1}\n{o2}\n{o3}\n{o4}")

# 3.2 The loop asks for a menu option and displays the functions depending on the option selected.
while True:
    menu()
    #This block is to validate the user enters an integer number
    while True: 
        try:
            opcion= int(input('Seleccione la acción que desea realizar: '))
            break
        except ValueError:
            print('¡ERROR! Porfavor inserte una opción correcta (1, 2, 3 o 4)')
    
    # This block display the function depending on the option selected
    if opcion == 1:
        agregar_producto()
    elif opcion == 2:
        mostrar_inventario()
    elif opcion == 3:
        calcular_estadisticas()
    elif opcion==4:
        print('Adios!\nVuelve pronto')
        break
    else:
        print('No tenemos esa opción! Introduce un valor correcto')
    
    #This block asks the user, after executing the function selected, whether they want to return to the main menu or exit the program.
    pregunta= input('¿Deseas volver la menu principal? (Si/No): ').lower()
    if pregunta != 'si':
        print('Adios!')
        break
        


    
    
