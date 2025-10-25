import openpyxl

# file --> workbook --> sheet --> rows --> cells

file = "/Users/abhishekkumar/Desktop/salenium deep/day_14_incomplete/simple_test_file.xlsx"

workbook = openpyxl.load_workbook(file)

sheet = workbook['Sheet1']

rows = sheet.max_row
cols = sheet.max_column

for r in range(1,rows+1):
    for c in range(1,cols+1):
        print(sheet.cell(r,c).value ,end=' ')
    print()