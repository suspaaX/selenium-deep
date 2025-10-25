import openpyxl

# file-->open_workbook-->sheet-->rows-->col-->cells

file = '/Users/abhishekkumar/Desktop/salenium deep/day_14_incomplete/Blank_2.xlsx'

open_workbook=openpyxl.load_workbook(file)

sheet = open_workbook.active

sheet.cell(1,1).value=('id')
sheet.cell(1,2).value=('name')
sheet.cell(1,3).value=('designation')

sheet.cell(2,1).value=('01')
sheet.cell(2,2).value=('ramesh')
sheet.cell(2,3).value=('engineer')

sheet.cell(3,1).value=('02')
sheet.cell(3,2).value=('sohan')
sheet.cell(3,3).value=('doctor')

sheet.cell(4,1).value=('03')
sheet.cell(4,2).value=('radhe')
sheet.cell(4,3).value=('salesman')

open_workbook.save(file)