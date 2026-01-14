import gspread

class Sheets:
	def __init__(self,idLibro):
		self.sheet = gspread.service_account(filename='./credentials/credentials.json')	
		self.libro = self.sheet.open_by_key(idLibro)

	def abrirHoja(self,nombreHoja):
		self.hoja = self.libro.worksheet(nombreHoja)

	def totalFilas(self,nroColumna):
		return len(self.hoja.col_values(nroColumna))
	
	def insertNewFila(self,tuplaFila):
		self.hoja.append_row(tuplaFila)
	
	def getColumna(self,nroColumna):
		return self.hoja.col_values(nroColumna)

	def getFila(self,nroFila):
		return self.hoja.row_values(nroFila)

	def getValorCelda(self,nroFila,nroColumna):
		return self.hoja.cell(nroFila,nroColumna).value

	def getValorCells(self,cells):
		return self.hoja.get(cells)

	def updateCeldas(self,cell,tuplaValuesCell):
		self.hoja.update(cell,tuplaValuesCell)

	def obtenerTodosLosValoresListas(self):
		return self.hoja.get_all_values()

	def obtenerTodosLosValoresDiccionarios(self):
		return self.hoja.get_all_records()

class Sheets2:
	def __init__(self,idLibro):
		self.sheet = gspread.service_account(filename='./resources/credentials2.json')
		self.libro = self.sheet.open_by_key(idLibro)

	def abrirHoja(self,nombreHoja):
		self.hoja = self.libro.worksheet(nombreHoja)

	def updateCeldas(self,cell,tuplaValuesCell):
		self.hoja.update(cell,tuplaValuesCell)

	def insertNewFila(self,tuplaFila):
		self.hoja.append_row(tuplaFila)

	def obtenerTodosLosValoresListas(self):
		return self.hoja.get_all_values()