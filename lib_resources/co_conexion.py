import pymysql
class Database:
    def __init__(self):
        self.connection = pymysql.connect(
            host = '', 
            user = '',
            password = '',
            port = '',
            db = '',
        )
        self.cursor = self.connection.cursor()
        print("Conexion a base de datos kardpainodata exitosa")

    def db_close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("Conexión a base de datos kardpainodata cerrada.")

    def consultaLiquidacion(self, titulo, kardex):
        sql = f'''select KRPubNroLiq, KRPubInfFch from tmkar70 where KRPubTReg = '{titulo}' and KarCod = '{kardex}' and KRPubIndReg = '12';'''
        try:
            self.cursor.execute(sql)
            info = self.cursor.fetchall()
            return info
        except Exception as e:
            print(f"Error al ejecutar el SQL consultaOficinaRegistral\n", str(e))
            return False
    
    def consultaOficina(self, titulo, kardex):
        sql = f'''select OfiCod from tmkar70 where KRPubTReg = '{titulo}' and KarCod = '{kardex}' and KRPubIndReg = '11';'''
        try:
            self.cursor.execute(sql)
            info = self.cursor.fetchall()
            return info
        except Exception as e:
            print(f'Error al ejecutar el SQL consultaOficina\n', str(e))
            return False
        
    def consultaDatosLiquidacion(self, liquidacion):
        sql = f'''select LRegPubTCod from tmlrp10 where LRegPubCod = '{liquidacion}';'''
        try:
            self.cursor.execute(sql)
            info = self.cursor.fetchall()
            return info
        except Exception as e:
            print(f'Error al ejecutar el SQL consultaDatosLiquidacion\n', str(e))
            return False
        
    def consultaCodOficina(self):
        sql = '''select oficod, OfiDes from tbofi10;'''
        try:
            self.cursor.execute(sql)
            info = self.cursor.fetchall()
            return info
        except Exception as e:
            print('Error al ejecutar el SQL consultaCodOficina')

    def consultaKardex(self, titulo):
        sql = f'''select KarCod from tmkar70 where KRPubTReg = '{titulo}' and KRPubIndReg = '11';'''
        try:
            self.cursor.execute(sql)
            info = self.cursor.fetchall()
            return info
        except Exception as e:
            print('Error al ejecutar el SQL consultaKardex')