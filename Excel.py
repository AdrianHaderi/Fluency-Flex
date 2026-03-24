from openpyxl import Workbook
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import CellIsRule
import shelve 
import datetime

topPointer = 2

wb = Workbook()
wsts = wb.active
wsts.title = "Topic Sheet1"

def CreateNewClass():
    class_name = input("Enter a title name for your class: ")
    wscs = wb.active
    wscs.title = class_name

def 

def AddNames(class_name):
    global topPointer
    while True:
        Name = input("Enter Student Name: ")
        if Name.lower() != "done":
            wsts.cell(row=topPointer,column=1,value=Name)
            topPointer+=1
            wb.save(f"{class_name}.xlsx")
        else:
            break

AddNames()