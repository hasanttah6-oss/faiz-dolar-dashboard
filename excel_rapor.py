from datetime import datetime

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, Reference


def excel_olustur(data, dosya):
    data.to_excel(dosya, index=False, sheet_name="Rapor")

    wb = load_workbook(dosya)
    ws = wb["Rapor"]

    baslik = PatternFill("solid", fgColor="1F4E78")
    beyaz = Font(color="FFFFFF", bold=True)
    ince = Side(style="thin", color="CCCCCC")

    for cell in ws[1]:
        cell.fill = baslik
        cell.font = beyaz
        cell.alignment = Alignment(horizontal="center")

    for row in ws.iter_rows():
        for cell in row:
            cell.border = Border(left=ince, right=ince, top=ince, bottom=ince)

    for col in ws.columns:
        uzunluk = max(len(str(c.value)) if c.value else 0 for c in col)
        ws.column_dimensions[col[0].column_letter].width = max(uzunluk + 3, 14)

    for row in range(2, ws.max_row + 1):
        for col in ["B", "C", "D", "E", "F", "G", "H"]:
            ws[f"{col}{row}"].number_format = "0.00"

        kazanan = ws[f"I{row}"].value
        if kazanan == "Faiz":
            ws[f"I{row}"].fill = PatternFill("solid", fgColor="C6EFCE")
        elif kazanan == "Dolar":
            ws[f"I{row}"].fill = PatternFill("solid", fgColor="FFC7CE")
        elif kazanan == "Euro":
            ws[f"I{row}"].fill = PatternFill("solid", fgColor="D9EAF7")

    dash = wb.create_sheet("Dashboard")

    dash["A1"] = "YATIRIM KARŞILAŞTIRMA PANELİ"
    dash["A1"].font = Font(size=18, bold=True)

    dash["A3"] = "Son Güncelleme"
    dash["B3"] = datetime.now().strftime("%d.%m.%Y %H:%M")

    dash["A5"] = "Toplam Ay"
    dash["B5"] = ws.max_row - 1

    dash["A6"] = "Faiz Kazandığı Ay"
    dash["B6"] = '=COUNTIF(Rapor!I:I,"Faiz")'

    dash["A7"] = "Dolar Kazandığı Ay"
    dash["B7"] = '=COUNTIF(Rapor!I:I,"Dolar")'

    dash["A8"] = "Euro Kazandığı Ay"
    dash["B8"] = '=COUNTIF(Rapor!I:I,"Euro")'

    dash["A10"] = "Ortalama Dolar Artışı"
    dash["B10"] = '=AVERAGE(Rapor!E:E)'

    dash["A11"] = "Ortalama Euro Artışı"
    dash["B11"] = '=AVERAGE(Rapor!F:F)'

    dash["A12"] = "Ortalama Faiz Getirisi"
    dash["B12"] = '=AVERAGE(Rapor!G:G)'

    dash["A14"] = "Genel Kazanan"
    dash["B14"] = '=INDEX({"Faiz","Dolar","Euro"},MATCH(MAX(B6:B8),B6:B8,0))'

    for cell in ["A3", "A5", "A6", "A7", "A8", "A10", "A11", "A12", "A14"]:
        dash[cell].font = Font(bold=True)

    chart = LineChart()
    chart.title = "Dolar / Euro / Faiz Karşılaştırması"
    chart.y_axis.title = "%"
    chart.x_axis.title = "Ay"

    data_ref = Reference(ws, min_col=5, max_col=7, min_row=1, max_row=ws.max_row)
    cats = Reference(ws, min_col=1, min_row=2, max_row=ws.max_row)

    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats)
    chart.height = 11
    chart.width = 24

    dash.add_chart(chart, "A17")

    wb.save(dosya)