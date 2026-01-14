from lib_resources.co_sheets import *
from lib_resources.co_funciones import *

def obtener_ultima_fila(datsheets):
    for i in range(len(datsheets),0,-1):
        if datsheets[i-1]!='':
            return i
    return None

def obtenerDatosSheet():
    ruta='./credentials/datos_sheet.json'
    variable='idLibro'
    libro=getVariable(ruta,variable)
    sheet =Sheets(libro)
    sheet.abrirHoja("Hoja 1")
    dataSheet =sheet.obtenerTodosLosValoresListas()
    return dataSheet

def actualizarEstadoSheets(titulo, estado, kardex):
    try:
        ruta = './credentials/datos_sheet.json'
        variable = 'idLibro'
        libro = getVariable(ruta, variable)
        sheet = Sheets(libro)
        sheet.abrirHoja("Hoja 1")
        
        dataSheet = sheet.obtenerTodosLosValoresListas()
        if estado == 'E':
            nuevo_estado = 'ERROR'
        elif estado == 'A':
            nuevo_estado = 'APROBADO'
        
        for i, fila in enumerate(dataSheet):
            if i == 0:  
                continue
            if fila[1] == titulo and fila[0] == kardex:  
                fila[4] = nuevo_estado  
                celda = f"E{i + 1}"  
                sheet.updateCeldas(celda, [[nuevo_estado]]) 
                print(f"Estado actualizado para título {titulo} a {nuevo_estado}")
                return True
    except Exception as e:
        print(e)
        return False