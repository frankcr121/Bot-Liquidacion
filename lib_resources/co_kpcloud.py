
from lib_resources.co_getsheets import *
import time
from datetime import datetime, timedelta
import re

def kpcloud_logueo(page):
    try:
        page.goto("", wait_until = "networkidle")
        usuario = 'AAAAA'
        contrasena = 'EEEEEE'
        page.wait_for_selector('#user')
        page.locator('#user').press_sequentially(usuario, delay = 0)
        page.wait_for_selector('#password')
        page.locator('#password').press_sequentially(contrasena, delay = 0)
        page.click('#login')
        page.wait_for_selector('#MENUHORIZONTAL_MPAGE')
        return True
    except Exception as e:
        print("Error al loguarse al KPCloud\n",e)
        return False

def kpcloud_liquidacion(page, titulo, kardex, monto, ofiCod, tipo_liq):
    try:
        page.wait_for_selector("#vLOGOSISTEMA_MPAGE")
        page.goto("", wait_until = "networkidle")
        page.wait_for_selector("#TABLE6")
        fecha_actual = datetime.now()
        fecha_formateada = fecha_actual.strftime("%d/%m/%Y %H:%M:%S")
        page.locator("#LREGPUBOFICOD").select_option(ofiCod)
        page.locator('#LREGPUBTTRA').select_option('P')
        page.locator('#LREGPUBTCOD').select_option(tipo_liq)
        page.locator('#LRPUBDTREG_0001').fill(titulo)
        page.locator('#KARCOD_0001').fill(kardex)
        page.locator('#LRPUBDINDREG_0001').select_option('15')
        page.locator('#LRPUBDMON_0001').fill(monto)  
        page.click('#GUARDAR')
        time.sleep(5)
        page.locator('#LRPUBDRRPPFCH_0001').fill(fecha_formateada)
        page.locator('#LREGPUBRRPPFCH').fill(fecha_formateada)
        page.locator('#LREGPUBBAN').select_option('12')
        page.locator("#vIMGADJUNTO_0001").click()
        iframe = page.frame_locator('#gxp0_ifrm')
        with page.expect_file_chooser() as fc_info:  
            iframe.locator('#FILEUPLOAD1Container > div > div.row.fileupload-buttonbar > div.col-lg-7 > span.btn.btn-success.fileinput-button').click()
            file_chooser = fc_info.value
            file_chooser.set_files(f"./documentos/{kardex}/{titulo} {kardex}.pdf")  
            time.sleep(1)
            iframe.locator('#ADJUNTAR').click()
        page.click('#GUARDAR')
        time.sleep(5)
        print('Se guardo la liquidacion')
        return True
    except Exception as e:  
        print(e)
        return False