import csv
import os

def guardar_csv(inventario):
    print('---------------------------\n♦ Guardar cambios en inventario♦ \n---------------------------')
    try:
        with open("Historia_Usuario_S3/inventario.csv", "w",newline="",encoding= "utf-8") as archivo:
            escri = csv.writer(archivo)
            escri.writerow(inventario[0].keys())
            for i in inventario:
                escri.writerow(i.values())
        ruta = os.path.join(os.getcwd(), "inventario.csv")
        print(r"Inventario con Cambios Guardado en: ",ruta)
    except FileNotFoundError:
        print('El archivo no existe, se ha creado un nuevo archivo con las columnas predeterminadas')
        with open("Historia_Usuario_S3/inventario.csv", "w",newline="",encoding= "utf-8") as archivo:
            escri = csv.writer(archivo)
            escri.writerow(['Nombre','Precio','Cantidad'])

def cargar_csv():
    print('---------------------------\n♦ Carga de archivo inventario♦ \n---------------------------')
    try:
        with open("Historia_Usuario_S3/inventario.csv", "r", encoding= "utf-8") as archivo:
            cont= 0
            si_no= 'Fusión'
            inventario=[]
            print('Nombre,Precio,Cantidad')
            for i in archivo:
                i= i.rstrip("\n")
                colum= i.split(',') 
                if len(colum)>1 and colum[0]!='Nombre':
                    print(i)
                    inventario.append({"Nombre": colum[0], "Precio": float(colum[1]), "Cantidad": int(colum[2])})
                if len(colum)==1:
                    cont= cont+1
            while True:
                ask= input('¿Sobreescribir inventario actual? (S/N): ').lower()
                if ask=='s':
                    with open("Historia_Usuario_S3/inventario.csv", "w",newline="") as archivo:
                        escri = csv.writer(archivo)
                        escri.writerow(inventario[0].keys())
                        for i in inventario:
                            escri.writerow(i.values())
                    print('El inventario se sobrescribio exitosamente!')
                    si_no='Reemplazo'
                    break
                else:
                    break
            print(f"Resumen de la operación: Productos cargados: {len(inventario)}\nFilas Inválidas: {cont}\nAcción: {si_no}")
                                    
    except FileNotFoundError:
        print('El archivo no existe, se ha creado un nuevo archivo con las columnas predeterminadas')
        with open("Historia_Usuario_S3/inventario.csv", "w",newline="") as archivo:
            escri = csv.writer(archivo)
            escri.writerow(['Nombre','Precio','Cantidad'])
