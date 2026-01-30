import openpyxl

class Excel_File_Oper_Methods:

    @staticmethod
    def open_excel_file(file_path, sheet_name):
        excel_file = openpyxl.load_workbook(file_path)
        excel_sheet = excel_file[sheet_name]
        return excel_sheet,excel_file

    @staticmethod
    def close_excel_file(excel_file_path):
        excel_file_path.close()

    @staticmethod
    def get_max_rows(file_path, sheet_name):
        excel_sheet,excel_file = Excel_File_Oper_Methods.open_excel_file(file_path, sheet_name)
        max_rows = excel_sheet.max_row
        Excel_File_Oper_Methods.close_excel_file(excel_file)
        return max_rows

    @staticmethod
    def get_data_from_excel(file_path, sheet_name, row_num, col_num):
        excel_sheet,excel_file = Excel_File_Oper_Methods.open_excel_file(file_path,sheet_name)
        data = excel_sheet.cell(row_num,col_num).value
        Excel_File_Oper_Methods.close_excel_file(excel_file)
        return data

    @staticmethod
    def write_data_to_excel(file_path, sheet_name, row_num, col_num, data):
        excel_sheet,excel_file = Excel_File_Oper_Methods.open_excel_file(file_path,sheet_name)
        excel_sheet.cell(row_num,col_num).value = data
        excel_file.save(file_path)
        Excel_File_Oper_Methods.close_excel_file(excel_file)
