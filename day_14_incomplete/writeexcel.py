# import openpyxl
# import openpyxl.workbook


# #file-->workbook-->sheet-->row-->cells

# file = "/Users/abhishekkumar/Desktop/simple_test_file copy 2.numbers.xlsx"

# workbook = openpyxl.load_workbook(file)

# sheet = workbook.active

# for row in range(1,1):
#     for col in range(1,1):

#         sheet.cell(row,col).value="welcome"


# workbook.save(file)



import openpyxl
import openpyxl.workbook


#file-->workbook-->sheet-->row-->cells

file = "/Users/abhishekkumar/Desktop/simple_test_file copy 2.numbers.xlsx"

workbook = openpyxl.load_workbook(file)

sheet = workbook.active

sheet.cell(1,1).value="123"
sheet.cell(1,2).value="tk"

sheet.cell(2,1).value="564"
sheet.cell(1,2).value="jk"

sheet.cell(3,1).value="457"
sheet.cell(1,2).value="dk"

workbook.save(file)









