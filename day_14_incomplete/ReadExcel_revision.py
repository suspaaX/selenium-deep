import openpyxl
import openpyxl.workbook

'file --> workbook --> sheet -- > row --> cell'


file = ('/Users/abhishekkumar/Desktop/salenium deep/day_14/file_example_XLS_10.xls')


workbook = openpyxl.load_workbook(file)

sheet = workbook['Sheet1']

rows = sheet.max_row
cols = sheet.max_column

for row in rows:
    for col in cols:
        print(sheet.cell(row,col).value)
    print()

    