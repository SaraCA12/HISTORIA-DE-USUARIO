# Definition of functions

#First we read the inventory archive

# 1. Function to add a new product to the inventory

def agregar_producto(inventario):
    """_summary_
    This function asks the user the values: name, price and quantity of the product; it validates the correct entry of data.
    Returns:
        Dictionary with the data of new products
    """
    print('---------------------------\n♦ Adición de productos♦ \n---------------------------')
    def producto():   
        nombre= input('Inserte el nombre del producto: ').lower()
        while True:   # While is used to ask the user for a value until it enters the correct type of value
            try:      # Try and except are used to validate that the type of data entered is correct
                precio = abs(float(input('Inserte el precio del producto: ')))
                break
            except ValueError:
                print('¡ERROR! Porfavor inserte un valor correcto (Número)')
        while True:   
            try:
                cantidad = abs(int(input('Inserte la cantidad del producto: ')))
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

# 2. Function to show all the elements of the inventory

def mostrar_inventario(inventario):
    """_summary_
    Returns:
        Shows all the elements in the inventory with their respective keys and values
    """
    print('---------------------------\n♦ Productos en el inventario ♦\n---------------------------')
    for i in inventario: # for is used to go through all dictionaries in the inventory list and print them.
        print(f"Producto {inventario.index(i)+1}: Nombre: {i['Nombre']} || Precio: {i['Precio']} || Cantidad: {i['Cantidad']}" )

# 3. Function to find a product

def buscar_producto(inventario):
    """_summary_
    Asks the user for the product name; if the product is in the inventory, it returns its information. Otherwise, it gives the user the option to add the product to the inventory.
    Returns:
        The information of the product selected
    """
    print('---------------------------\n♦ Buscador de productos♦ \n---------------------------')
    while True: 
        nombre= input('Ingresa el nombre del producto que deseas buscar: ').lower()
        lista=[]
        for i in inventario: #The loop goes through all the inventory items and print every line
            if i['Nombre']==nombre:
                print('Producto encontrado: ')
                print(f"Nombre: {i['Nombre']} || Precio: {i['Precio']} || Cantidad: {i['Cantidad']} ")
            lista.append(i['Nombre'])
            
        if nombre not in lista: # Informs the user that the product was not found, but offers the option to add it to the inventory
                preg = input('Producto no encontrado, (si deseas agregar el producto escribe y): ').lower()
                if preg == 'y':
                    agregar_producto(inventario)
                    
        preguntar = input('¿Desea buscar otro producto? (No): ').lower()
        if preguntar == "no":
            break

# 4. Function to update the product information

def actualizar_producto(inventario):
    """_summary_
    Asks the user for the product name to update; if the product is in the inventory, it asks which specific field to update and then asks the new value (this value will be validated). Otherwise, it gives the user the option to add the product to the inventory.
    Returns:
        A dictionary of the selected product with the updated information
    """
    print('---------------------------------\n♦ Actualización de productos ♦ \n--------------------------------')
    while True:
        name= ''
        while True: 
            nombre= input('Ingresa el nombre del producto que deseas actualizar: ').lower()
            lista=[]
            for i in inventario:
                lista.append(i['Nombre'])
                
            if nombre not in lista: # Informs the user that the product was not found, but offers the option to add it to the inventory
                preg = input('Producto no encontrado, (si deseas agregar el producto escribe y): ').lower()
                if preg == 'y':
                    agregar_producto(inventario)
            elif nombre in lista:
                name=nombre
                break
        
        while True: # Asks the user which information to update; if the user enters a value other than 1, 2, or 3, it prints 'Invalid option' and ask again for a new value.
            actualizar= input('¿Que deseas actualizar?\n1. Nombre\n2. Precio\n3. Cantidad\nSelecciona un número: ')
            if actualizar=='1':
                nuevonombre= input('Inserte el nuevo nombre del producto: ').lower()
                for i in inventario:
                    if i['Nombre']== name:
                        i['Nombre']= nuevonombre
                        print(f"Nombre del producto actualizado exitosamente!\nNombre: {i['Nombre']} || Precio: {i['Precio']} || Cantidad: {i['Cantidad']} ")
            elif actualizar=='2':
                while True:  
                    try:
                        nuevoprecio = abs(float(input('Inserte el nuevo precio del producto: ')))
                        break
                    except ValueError:
                        print('¡ERROR! Porfavor inserte un valor correcto (Número)')
                for i in inventario:
                    if i['Nombre']== name:
                        i['Precio']= nuevoprecio
                        print(f"Precio Actualizado Exitosamente!\nNombre: {i['Nombre']} || Precio: {i['Precio']} || Cantidad: {i['Cantidad']} ")
            elif actualizar=='3':
                while True:  
                    try:
                        nuevacantidad = abs(int(input('Inserte la nueva cantidad del producto: ')))
                        break
                    except ValueError:
                        print('¡ERROR! Porfavor inserte un valor correcto (Número)')
                for i in inventario:
                    if i['Nombre']== name:
                        i['Cantidad']= nuevacantidad
                        print(f"Cantidad Actualizada Exitosamente!\nNombre: {i['Nombre']} || Precio: {i['Precio']} || Cantidad: {i['Cantidad']} ")
            
            else: 
                print('Opción no disponible') 
            nuevaactualizacion= input('¿Deseas actualizar otro item del mismo producto? (No): ').lower()
            
            if nuevaactualizacion== "no":
                break
        
        nuevocambio= input('¿Deseas actualizar otro producto? (No): ').lower()
        if nuevocambio== "no":
            break
    

# 5. Funtion to delete a product

def eliminar_producto(inventario):
    """_summary_
    Asks the user for the product name to delete; if the product is in the inventory, it deletes that product information. Otherwise, it gives the user the option to add the product to the inventory.
    """
    print('---------------------------\n♦ Eliminación de productos ♦ \n---------------------------')
    while True:
        name= ''
        while True: 
            nombre= input('Ingresa el nombre del producto que deseas eliminar: ').lower()
            lista=[]
            for i in inventario:
                lista.append(i['Nombre'])
                
            if nombre not in lista: # Informs the user that the product was not found, but offers the option to add it to the inventory
                preg = input('Producto no encontrado, (si deseas agregar el producto escribe y): ').lower()
                if preg == 'y':
                    agregar_producto(inventario)
                    
            elif nombre in lista:
                name=nombre
                break
        
        # Block to delete product information of the product selected
        for i in inventario:
            if i['Nombre']== name:
                inventario.pop(inventario.index(i))
                print(f"Producto Eliminado Exitosamente! ")
        
        eliminaotro= input('¿Deseas eliminar otro producto? (No): ').lower()
        if eliminaotro== "no":
            print('Vuelve pronto!')
            break

# 6. Function to calculate basic stadistics

def calcular_estadisticas(inventario):
    """_summary_
    Returns:
        Displays four lines with the basic inventory statistics: the total sum, the overall value calculated as each price multiplied by its quantity, the most expensive product, and the product with the highest stock.
    """
    print('---------------------------\n♦ Estadisticas del inventario ♦\n---------------------------')
    # The first operation uses a for loop to go through the list and add the values of all the 'Cantidad' keys of the dictionaries.
    unidades_totales= 0
    for i in inventario:
        unidades_totales = unidades_totales + i['Cantidad']
    
    # This operation uses a for loop to multiply the 'Cantidad' and 'Precio' values of each dictionary and sum them into a single variable.
    valor_total= 0
    for i in inventario:
        subtotal = i["Precio"] * i['Cantidad']
        valor_total = valor_total + subtotal

    # The loop goes through all the values of the 'Precio' key, selects the highest one, and then uses a loop to print the information of the product with the highest price.
    producto_mas_caro= []
    for i in inventario:
        producto_mas_caro.append(i["Precio"])
    producto_mas_caro= max(producto_mas_caro)
    producto_caro= []
    for i in inventario:
        if i['Precio']==producto_mas_caro:
            producto_caro.append(f"Nombre: {i["Nombre"]}, Precio: {producto_mas_caro} $")
    
    # The loop goes through all the values of the 'Cantidad' key, selects the highest one, and then uses a loop to print the information of the product with the highest quantity. 
    producto_mas_stock= []
    for i in inventario:
        producto_mas_stock.append(i["Cantidad"])
    producto_mas_stock= max(producto_mas_stock)
    producto_stock= []
    for i in inventario:
        if i['Cantidad']==producto_mas_stock:
            producto_stock.append(f"Nombre: {i["Nombre"]}, Cantidad: {producto_mas_stock}")
    
    print(f"Unidades totales en el inventario: {unidades_totales}\nValor total de unidades y precio: {valor_total} $\nProducto mas costoso: {producto_caro}\nProducto con mayor stock: {producto_stock}")