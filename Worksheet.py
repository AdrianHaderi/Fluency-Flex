from docx import Document
from docx.shared import Pt, Inches
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import MathsAlgorithms as ma

# Function to add borders to a table

document = Document()

def set_table_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr

    borders = OxmlElement('w:tblBorders')
    for border_name in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '6')   
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), '000000')
        borders.append(border)

    tblPr.append(borders)


def remove_top_padding(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    top = OxmlElement('w:top')
    top.set(qn('w:w'), '0')
    top.set(qn('w:type'), 'dxa')
    tcMar.append(top)
    tcPr.append(tcMar)


section = document.sections[0]
section.top_margin = Inches(0.6)
section.bottom_margin = Inches(0.4)
section.left_margin = Inches(0.5)
section.right_margin = Inches(0.5)

questions = [
    f"1) Calculate {ma.NumberTimesDecimal()}\n\n\n\n\n",
    f"2) Calculate {ma.NumberDivideNumber()}\n\n\n\n\n",
    f"3) Find the LCM of {ma.LowestCommonMultiple()}\n\n\n\n\n",
    f"4) Find the HCF of {ma.HighestCommonFactor()}\n\n\n\n\n",
    f"5) Express {ma.ProductOfPrimeFactors()} as a product of its prime factors\n\n\n\n\n",
    "6) Calculate (1 + 3²) – √27 + 7\n\n\n\n\n",
    f"7) Calculate {ma.AddingTwoFractions()}\n\n\n\n\n",
    f"8) Calculate {ma.TimesTwoFractions()}\n\n\n\n\n",
    f"9) Convert {ma.ConvertIntoImproperFraction()} to an improper fraction\n\n\n\n\n",
    f"10) Round {ma.Rounding()}\n\n\n\n\n",
    f"11) Place in order of smallest to biggest:\n{ma.SmallestToBiggest()}\n\n\n\n\n",
    f"12) Simplify {ma.Simplify()}\n\n\n\n\n"
]

# Title line
p = document.add_paragraph()
titletext = p.add_run("Year 10 fluency test Week  ___                                          Name: __________________________")
titletext.font.bold = True
titletext.font.size = Pt(12)

# 2 columns, 6 rows (12 questions)
table = document.add_table(rows=6, cols=2)
table.allow_autofit = True
set_table_borders(table)



hdr_cells = table.rows[0].cells
headers = ["Year 10 fluency week 10", "Age"]

q_index = 0
for r in range(6):
    for c in range(2):
        cell = table.rows[r].cells[c]
        remove_top_padding(cell)

        # Add question text
        p = cell.paragraphs[0]
        run = p.add_run(questions[q_index])
        run.font.size = Pt(12)

        # Make each box tall enough to fill the page evenly
        cell.height = Inches(1.4)

        q_index += 1

# Set column widths
for row in table.rows:
    row.cells[0].width = Inches(4)
    row.cells[1].width = Inches(4)

document.save("WorksheetQuestions.docx")


