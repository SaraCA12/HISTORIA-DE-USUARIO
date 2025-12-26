# USER STORY 1 - Inventory Product Registration

# 1.  Data input and validation

# 1.1 Request the product name from the user
nombre= input('Inserte el nombre del producto: ')
# 1.2 Ask the user for the product price and validate that the input is a float or int value; if not, keep asking until the input is valid.
while True: 
    try:
        precio = float(input('Inserte el precio del producto: '))
        break
    except ValueError:
        print('¡ERROR! Porfavor inserte un valor correcto (Número)')
# 1.3 Ask the user for the product quantity and validate that the input is an int value; if not, keep asking until the input is valid
while True:   
    try:
        cantidad = int(input('Inserte la cantidad del producto: '))
        break
    except ValueError:
        print('¡ERROR! Porfavor inserte un valor correcto (Número entero)')

# 2. Total cost calculation 

costo_total= precio*cantidad

# 3. Show results

print(f"Producto:  {nombre} \nPrecio Unitario: {precio}$ \nCantidad de Producto: {cantidad} \nCosto total: {round(costo_total,2)} $ ")

#This program asks the user for the name, price, and quantity of a product; it verifies that the price is a numeric value (int or float) 
# and that the quantity is an integer number (int). If the user enters incorrect data, the program will repeat the request until a valid value is provided. 
# Once the correct data is obtained, it calculates the total cost of the product by multiplying the price by the entered quantity. 
# Finally, it displays the provided data along with the resulting total cost.