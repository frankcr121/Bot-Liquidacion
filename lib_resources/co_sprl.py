from lib_resources.co_conexion import Database
from lib_resources.co_funciones import *
from lib_resources.re_email import *
import os, time


def validar_monto(page, monto):
    try:
        try:
            page.wait_for_selector("body > app-root > app-main > nz-layout > nz-layout > nz-content > detalle-titulo > div > nz-spin > div > span:nth-child(8) > nz-card > div > form > div:nth-child(1) > div", timeout = 2000)
            monto_sprl = page.locator("body > app-root > app-main > nz-layout > nz-layout > nz-content > detalle-titulo > div > nz-spin > div > span:nth-child(8) > nz-card > div > form > div:nth-child(1) > div").inner_text()
        except:
            page.wait_for_selector("body > app-root > app-main > nz-layout > nz-layout > nz-content > detalle-titulo > div > nz-spin > div > span > nz-card > div > form > div:nth-child(1) > div", timeout = 2000)
            monto_sprl = page.locator("body > app-root > app-main > nz-layout > nz-layout > nz-content > detalle-titulo > div > nz-spin > div > span > nz-card > div > form > div:nth-child(1) > div").inner_text()
        monto_sprl = monto_sprl.replace("Monto: S/ ", "").replace(",", ".").strip()
        monto_sprl = float(monto_sprl)
        monto = float(monto)
        if monto == monto_sprl:
            return True
        else:
            return False 
    except Exception as e:
        print(e)

def sprl_pagar(page, monto, titulo, kardex):
    try:
        verif_monto = validar_monto(page, monto)
        if not verif_monto:
            to_s = ""
            msje = "El monto del sheet no coincide con el monto del SPRL"
            print(msje)
            enviar_email(to_s, f"Error Bot Pago de Liquidaciones: Kardex {kardex} {titulo}", msje)
            return False
        radio_text = 'EN LINEA CON MI SALDO DISPONIBLE'
        page.click(f'text="{str(radio_text)}"')
        time.sleep(2)
        button_text = 'Pagar'
        page.click(f'text="{str(button_text)}"')
        return True
    except Exception as e:
        print(e)
        return False

def consultar_kardex(titulo, kardex):
    try:
        database = Database()
        consulta_kardex = database.consultaKardex(titulo)
        vkardex = consulta_kardex[0][0]
        if kardex == vkardex:
            return True
        return False
    except:
        return 0
    finally:
        database.db_close()
def matchOficina(ofiCod):
    try:
        database = Database()
        distritos = database.consultaCodOficina()
        for i in distritos:
            cod = i[0]
            if ofiCod == cod:
                distrito = i[1]
                return distrito
    except Exception as e:
        print(e)
    finally:
        database.db_close()
    
def sprl_guardar_pdf(page, titulo, kardex, monto, oficina, anio):
    try:
        html_a_pdf(page, titulo, kardex, monto, oficina, anio)
        return True
    except Exception as e:
        print(e)
        return False

def sprl_loguo(page):
    try:
        usuario = ''
        contrasena = ''
        page.wait_for_selector("#l-login > div:nth-child(5) > div > input")
        page.locator("#l-login > div:nth-child(5) > div > input").press_sequentially(usuario, delay = 200)
        page.wait_for_selector("#l-login > div:nth-child(6) > div > input")
        page.locator("#l-login > div:nth-child(6) > div > input").press_sequentially(contrasena, delay = 200)
        page.click("#l-login > div:nth-child(8) > button")
    except Exception as e:
        print("Ocurrio un error en Loguo_sprl", str(e))

def sprl_consulta(page, titulo, kardex, monto, oficina, anio):
    try:
        page.goto("")
        try:
            modal = page.wait_for_selector('#cdk-overlay-0 > nz-modal-container > div > div > div > div > a > img', timeout = 1000)
            if modal:
                page.click('#cdk-overlay-0 > nz-modal-container > div > div > button')
        except:
             print("No se detectó el modal")
        page.wait_for_selector("body > app-root > app-iniciar-sesion > nz-layout > div:nth-child(2) > div > div.backgroundSunarp > div > div > app-campo-login > nz-layout > div > div > nz-form-item > div.backgroundLogin.ant-col.ant-col-xs-24.ant-col-sm-24.ant-col-md-10.ant-col-lg-10.ant-col-xl-10 > div > div > div > app-card-glass > div > nz-content:nth-child(4) > form > nz-form-item > nz-form-control > div > div > div > button")
        page.click("body > app-root > app-iniciar-sesion > nz-layout > div:nth-child(2) > div > div.backgroundSunarp > div > div > app-campo-login > nz-layout > div > div > nz-form-item > div.backgroundLogin.ant-col.ant-col-xs-24.ant-col-sm-24.ant-col-md-10.ant-col-lg-10.ant-col-xl-10 > div > div > div > app-card-glass > div > nz-content:nth-child(4) > form > nz-form-item > nz-form-control > div > div > div > button")
        try:
            page.wait_for_selector("body > app-root > app-main > nz-layout > div > p", timeout=1000)
        except:
            sprl_loguo(page)
            sprl_consulta(page, titulo, kardex, monto, oficina, anio)
        page.goto("")
        page.click("body > app-root > app-main > nz-layout > nz-layout > nz-content > app-estado-titulo-pag-liq > div > div.card-list-body > div > div > nz-content > nz-spin > div > nz-card.ant-card.ant-card-bordered.ng-star-inserted > div > form > div > div > app-select-custom > div > div.ant-col.ant-col-xs-24.ant-col-sm-24.ant-col-md-23.ant-col-lg-23.ant-col-xl-23.ng-untouched.ng-pristine.ng-valid > nz-form-item > nz-form-control > div > div > nz-select > nz-select-top-control > nz-select-item")
        page.wait_for_selector('#cdk-overlay-0 > nz-option-container > div > cdk-virtual-scroll-viewport')
        page.keyboard.type(oficina)
        page.click(f'text="{str(oficina)}"')
        page.click('body > app-root > app-main > nz-layout > nz-layout > nz-content > app-estado-titulo-pag-liq > div > div.card-list-body > div > div > nz-content > nz-spin > div > nz-card:nth-child(3) > div.ant-card-body > form > app-select-input-custom > nz-row > nz-col:nth-child(1) > nz-form-item > nz-form-control > div > div > nz-select > nz-select-top-control > nz-select-item')
        page.click(f'text="{str(anio)}"')
        page.click("body > app-root > app-main > nz-layout > nz-layout > nz-content > app-estado-titulo-pag-liq > div > div.card-list-body > div > div > nz-content > nz-spin > div > nz-card:nth-child(3) > div.ant-card-body > form > app-select-input-custom > nz-row > nz-col:nth-child(2) > nz-form-item > nz-form-control > div > div > input")
        page.keyboard.type(titulo)
        page.click("body > app-root > app-main > nz-layout > nz-layout > nz-content > app-estado-titulo-pag-liq > div > div.card-list-body > div > div > nz-content > nz-spin > div > nz-card:nth-child(3) > div.ant-card-body > form > div > app-button > div > div > button")
        page.wait_for_selector("body > app-root > app-main > nz-layout > nz-layout > nz-content > detalle-titulo > div > nz-spin > div > div:nth-child(1) > div > nz-table > nz-spin > div > div > nz-table-inner-default > div > table > tbody > tr.ant-table-row > td:nth-child(1)")
        return True
    except Exception as e:
        print("Ocurrio un error en la pagina de SPRL\n ", str(e))
        return False

def sprl(page, titulo, kardex, monto, ofiCod, anio):
    try:
        to_s = ""
        oficina = matchOficina(ofiCod)

        verif_consuta = sprl_consulta(page, titulo, kardex, monto, oficina, anio)
        if not verif_consuta:
            msje = "El titulo no se encontro en la pagina SPRL, el registro del sheets puede ser erroneo\n Por favor verificar."
            print(msje)
            enviar_email(to_s, f"Error Bot Pago de Liquidaciones: kardex {kardex} {titulo}", msje)
            return False
        
        verif_pagar = sprl_pagar(page, monto, titulo, kardex)
        if not verif_pagar:
            return False
        
        verif_guardar_pdf = sprl_guardar_pdf(page, titulo, kardex, monto, oficina, anio)
        if not verif_guardar_pdf:
            msje = f"Error a la hora de generar el PDF. {kardex} {titulo}"
            print(msje)
            enviar_email(to_s, f"Error Bot Pago de Liquidaciones: kardex {kardex} {titulo}", msje)
            return False
        return True
    except Exception as e:
        print(e)
        return False
        
    