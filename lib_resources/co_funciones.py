import json
import re
import pdfkit
import os
from datetime import datetime

def html_a_pdf(page, titulo, kardex, monto, oficina, anio):
    try:
        path_to_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
        config = pdfkit.configuration(wkhtmltopdf=path_to_wkhtmltopdf)
        fecha_hora_hoy = datetime.now().strftime("%d/%m/%Y %I:%M %p")
        directorio = os.path.join("documentos", kardex)
        if not os.path.exists(directorio):
            os.makedirs(directorio)
        fecha_hora_pago = page.locator("body > app-root > app-main > nz-layout > nz-layout > nz-content > app-pago-titulo > div > table > thead > tr:nth-child(5) > th.th2").inner_text()
        html_content = f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Pago Procesado</title>
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica Neue, Arial, Noto Sans, sans-serif, Apple Color Emoji, Segoe UI Emoji, Segoe UI Symbol, Noto Color Emoji;
                    margin: 0;
                    padding: 0;
                }}
                .container {{
                    width: 500px; 
                    padding-left: 20px;
                }}
                .header {{
                    padding-left: 20px;
                    padding-top: 10px;
                    display: flex;
                    justify-content: space-between;
                    align-items: center; 
                    position: relative;
                }}
                .fecha {{
                    font-size: 12px;
                    text-align: left;
                    margin: 0; 
                }}
                .welcome {{
                    font-size: 12px;
                    text-align: center;
                    margin: 0; 
                    position: absolute;
                    left: 50%;
                    transform: translateX(-50%);
                    top: 10px; 
                }}
                .container-img{{
                    padding-left: 20px;
                    padding-top: 10px;
                    display: flex;
                    justify-content: space-between;
                    align-items: center; 
                    position: relative;
                }}
                .btn1{{
                    padding: 10px 20px; 
                    background-color: #00a0a3; 
                    color: white; 
                    font-size: 16px; 
                    border: none; 
                    border-radius: 3px; 
                    cursor: pointer; 
                    transition: background-color 0.3s ease; 
                }}
                .btn2{{
                    padding: 10px 20px; 
                    background-color: #89be23; 
                    color: white; 
                    font-size: 16px; 
                    border: none; 
                    border-radius: 3px; 
                    cursor: pointer; 
                    transition: background-color 0.3s ease; 
                }}
                table {{
                    width: 100%; 
                    border-collapse: collapse; 

                }}
                .th1 {{
                    text-align: left; 
                    padding: 2px;
                    padding-left: 15px; 
                    font-size: 13px;
                    background-color: #f0f0f0; 
                    border-bottom: 1px solid #fff;  
                    border-right: 2px solid #fff; 
                }}
                .th2 {{
                    text-align: left;
                    padding-left: 15px;
                    font-size: 15px;
                    font-weight: bold; 
                    background-color: #f0f0f0; 
                    border-bottom: 1px solid #fff;  
                }}
                .tp-1 {{
                    font-size: 15px;
                }}
                .tp-2 {{
                    font-size: 14px;
                }}
                .footer {{
                    margin-top: 0px;
                    font-size: 14px;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <p class="fecha">{fecha_hora_hoy}</p>
                <p class="welcome">Bienvenido a la Extranet de SUNARP</p>
            </div>
            <div class="container">
                <div class = "container-img">
                <img src="https://sprl.sunarp.gob.pe/sprl/assets/img/logo.jpg" alt="Logo SUNARP">
                <button class = "btn1">Imprimir</button>
                <button class = "btn2">Regresar</button>
                </div>
                <p class="tp-1">SUPERINTENDENCIA NACIONAL DE REGISTROS PUBLICOS</p>
                <p class="tp-2">Su pago se ha procesado con éxito</p>
                <table>
                    <tr>
                        <th class="th1">OFICINA</th>
                        <th class="th2">{oficina}</th>
                    </tr>
                    <tr>
                        <th class="th1">NÚMERO DE TÍTULO:</th>
                        <th class="th2">{anio} - 0{titulo}</th>
                    </tr>
                    <tr>
                        <th class="th1">DESCRIPCIÓN:</th>
                        <th class="th2">Pago Título Liquidado</th>
                    </tr>
                    <tr>
                        <th class="th1">CAJERO:</th>
                        <th class="th2">Web-Pago en Línea</th>
                    </tr>
                    <tr>
                        <th class="th1">FECHA Y HORA:</th>
                        <th class="th2">{fecha_hora_pago}</th>
                    </tr>
                    <tr>
                        <th class="th1">MONTO PAGADO:</th>
                        <th class="th2">S./{monto}</th>
                    </tr>
                    <tr>
                        <th class="th1">USUARIO ID:</th>
                        <th class="th2">JPAINOSC001</th>
                    </tr>
                    <tr>
                        <th class="th1">TIPO DE DOCUMENTO:</th>
                        <th class="th2">DNI</th>
                    </tr>
                    <tr>
                        <th class="th1">NÚMERO DE DOCUMENTO:</th>
                        <th class="th2">10148653</th>
                    </tr>
                    <tr>
                        <th class="th1">CORREO ELECTRÓNICO:</th>
                        <th class="th2">violeta@notariapaino.pe</th>
                    </tr>
                    <tr>
                        <th class="th1">NOMBRE/RAZÓN SOCIAL:</th>
                        <th class="th2">THOMAS THORNE CORIGLIANO</th>
                    </tr>
                    <tr>
                        <th class="th1">TIPO DE PAGO:</th>
                        <th class="th2">EN LINEA PREPAGO</th>
                    </tr>
                </table>
                <p class="footer">Para Usuario</p>
            </div>
        </body>
        </html>

        """
        ruta_pdf = os.path.join(directorio, f"{titulo} {kardex}.pdf")
        pdfkit.from_string(html_content, ruta_pdf, configuration=config)
        print(f"Se guardo el pdf {titulo} {kardex}")
    except Exception as e:
        print("Error en el proceso html_a_pdf(): ",e)

def getVariable(ruta,nomvariable):
    with open(ruta) as f:
        data=json.load(f) 
    valor=data[nomvariable]
    return valor

def getCadena(cadena):
    partes=cadena.split('\n')
    enunciado= partes[1]
    return enunciado

def normalizar_monto(monto):
    monto = re.sub(r'[,.](?=\d{3}(,|\.|$))', '', monto)
    return monto.replace(",", ".")

def consultar_saldo_registral(saldo_registral, monto):
    try:
        monto = float(monto)  
        saldo_registral = float(saldo_registral)
        if monto == saldo_registral or saldo_registral > monto:
            return True
        else:
            return False
    except Exception as e:
        print("Error en consultar_saldo_registral(): ",e)