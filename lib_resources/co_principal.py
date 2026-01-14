from lib_resources.co_kpcloud import *
from lib_resources.co_sprl import *
from lib_resources.co_conexion import Database
from lib_resources.co_sheets import *
from lib_resources.co_funciones import *
from lib_resources.re_email import * 
from api.api_consultar_sr import *

def obtenerDatos(titulo, kardex):
    try:
        database = Database()
        liquidacion_tupla = database.consultaLiquidacion(titulo, kardex)
        liquidacion = liquidacion_tupla[0][0]
        fecha_liq = liquidacion_tupla[0][1]
        anioS = fecha_liq.year
        anio = str(anioS)
        con_tipo_liqui = database.consultaDatosLiquidacion(liquidacion)
        tipo_liq = con_tipo_liqui[0][0]
        con_oficod_liqui = database.consultaOficina(titulo, kardex)
        ofiCod = con_oficod_liqui[0][0]
        return ofiCod, tipo_liq, anio
    except Exception as e:
        print(e)
        ofiCod = False
        tipo_liq = False
        anio = False
        return ofiCod, tipo_liq, anio
    finally:
        database.db_close()

def iniciar_proceso(page):
    try:
        destinatarios = ()
        datos_sheets = obtenerDatosSheet()
        print("Datos obtenidos de Sheets:", datos_sheets)

        for fila in datos_sheets[1:]:
            procesar_fila(page, fila, destinatarios)
    except Exception as e:
        print("Error en iniciar_proceso:", e)

def procesar_fila(page, fila, destinatarios):
    estado = fila[4]
    if str(estado).upper() == 'PENDIENTE':
        try:
            kardex, titulo, monto = fila[0], fila[1], fila[2]
            monto = normalizar_monto(monto)
            consul_kardex = consultar_kardex(titulo, kardex)
            
            if consul_kardex == 0:
                print(f"El titulo no existe, Por favor de verificar el registro del sheets, titulo {titulo}")
                estadoSheet = 'E'
                actualizarEstadoSheets(titulo, estadoSheet, kardex)
                enviar_email(
                    destinatarios,
                    f'BOT-LIQUIDACION: NO PUDO PROCESAR {titulo} - {kardex}',
                    f'El titulo no existe, Por favor de verificar el registro del sheets, titulo {titulo}'
                )
                return 
            if not consul_kardex:
                print(f"El titulo no corresponde con el kardex registrado en el sheets: {kardex}.")
                estadoSheet = 'E'
                actualizarEstadoSheets(titulo, estadoSheet, kardex)
                enviar_email(
                    destinatarios,
                    f'BOT-LIQUIDACION: NO PUDO PROCESAR {titulo} - {kardex}',
                    f'El titulo no corresponde con el kardex registrado en el sheets: {kardex}'
                )
                return 
            
            saldo_registral = api_consultar_saldo_registral(kardex)
            if not consultar_saldo_registral(saldo_registral, monto):
                print(f"Saldo insuficiente para el Kardex {kardex}.")
                estadoSheet = 'A'
                actualizarEstadoSheets(titulo, estadoSheet, kardex)
                enviar_email(
                    destinatarios,
                    f'BOT-LIQUIDACION: NO PUDO PROCESAR {titulo} - {kardex}',
                    f'El monto supera el saldo Registral del kardex {kardex}'
                )
                return 
            ofi_cod, tipo_liq, anio = obtenerDatos(titulo, kardex)
            if not ofi_cod:
                print(f"No se pudo procesar la liquidacion por un error del kardex del {titulo}-{kardex}")
                estadoSheet = 'E'
                actualizarEstadoSheets(titulo, estadoSheet, kardex)
                enviar_email(destinatarios,f"BOT-LIQUIDACION: NO PUDO PROCESAR {titulo} - {kardex}",f"No se pudo procesar la liquidacion por un error del kardex del {titulo}-{kardex}")
                return 
            if realizar_liquidacion(page, titulo, kardex, monto, ofi_cod, tipo_liq, anio):
                attachment_dirs = f'documentos/{kardex}/'
                enviar_email_pdf(
                    destinatarios,
                    f'BOT Pago de Liquidaciones: Kardex {kardex}',
                    f'Se registró exitosamente el pago de liquidación del Kardex: {kardex} {titulo}',
                    attachment_dirs
                )
        except Exception as e:
            print(f"Error al procesar fila {fila}: {e}")

def realizar_liquidacion(page, titulo, kardex, monto, ofi_cod, tipo_liq, anio):
    try:
        validar_sprl = sprl(page, titulo, kardex, monto, ofi_cod, anio)
        #validar_sprl = True
        if not validar_sprl:
            print(f"No se pudo validar SPRL para el Kardex {kardex}.")
            return False

        validar_logueo = kpcloud_logueo(page)
        if not validar_logueo:
            print("No se pudo loguear en KPCloud.")
            return False

        kpcloud_liquidacion(page, titulo, kardex, monto, ofi_cod, tipo_liq)
        estadoSheet = 'A'
        if not actualizarEstadoSheets(titulo, estadoSheet, kardex):
            print(f"Error al actualizar el estado en Sheets para el Kardex {kardex}.")
            return False

        print(f"Liquidación realizada con éxito para el Kardex {kardex}.")
        return True
    except Exception as e:
        print("Error en realizar_liquidacion():", e)
        to_s = ""
        estadoSheet = 'A'
        actualizarEstadoSheets(titulo, estadoSheet, kardex)
        enviar_email(to_s, "Error Bot liquidacion", f"No se pudo procesar el kardex: {kardex} {titulo}\n {e}")
        return False
