import openpyxl

# file -->workbook -->sheet -->row -->col -->cells


file = '/Users/abhishekkumar/Desktop/salenium deep/day_14_incomplete/Blank.xlsx'

workbook = openpyxl.load_workbook(file)

sheet = workbook.active


for r in range(1,6):
    for c in range(1,6):
        data = sheet.cell(r,c).value= 'welcome'
        
workbook.save(file)
