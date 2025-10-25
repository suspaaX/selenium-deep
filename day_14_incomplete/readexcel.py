import openpyxl
import openpyxl.workbook


#file-->workbook-->sheet-->row-->cells(col)


file = "/Users/abhishekkumar/Desktop/simple_test_file.xlsx"
workbook = openpyxl.load_workbook(file)
sheet = workbook["Sheet1"]

rows = sheet.max_row
cols=sheet.max_column

for row in range(1,rows+1):
    for col in range(1,cols+1):

        print(sheet.cell(row,col).value ,end="       ")

    print()


