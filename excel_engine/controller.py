import xlwings as xw

class ExcelController:
    def __init__(self):
        self.app = xw.apps.active or xw.App(visible=True)
        self.wb = self.app.books.active
        self.sheet = self.wb.sheets.active

