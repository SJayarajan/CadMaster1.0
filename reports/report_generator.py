#THIS FILE IS USED TO GENERATE THE EXCEL FILE FOR REPORTS
import os
import xlwt
from datetime import date
from database.db_manager import (get_block_summary,get_classified_summary,get_unclassified_blocks,get_all_drawings,)
from config.excel_styles import (Style0,Style1,Style2,Style4)
from dxf.dxf_reader import (extract_lwpolylines,polyline_summary)

#GENERATE EXCEL REPORT FUNCTION
def generate_excel_report(project_name):
    workbook = xlwt.Workbook()
    # =====================
    # BLOCK SUMMARY SHEET
    # =====================
    block_sheet = workbook.add_sheet("Block Summary")
    block_sheet.col(0).width = 18000
    block_sheet.col(1).width = 4000
    block_sheet.write_merge(0,0,0,1,"CAD MASTER - BLOCK SUMMARY",Style0)
    block_sheet.write(2,0,f"Project : {project_name}",Style1 )

    block_sheet.write(3,0,f"Report Date : {date.today()}",Style1)
    block_sheet.write(5, 0,"Block Name",Style4)
    block_sheet.write(5,1, "Quantity",Style4)
    summary = get_block_summary()
    row = 6
    for block_name, qty in summary:
        block_sheet.write(row,0,block_name,Style2)
        block_sheet.write(row,1,qty,Style2)
        row += 1
    # =====================
    # CLASSIFICATION SHEET
    # =====================
    class_sheet = workbook.add_sheet("Classification Summary" )
    class_sheet.write_merge(0, 0, 0, 1, "Classification Summary", Style0)
    class_sheet.write(3, 0, f"Report Date : {date.today()}", Style1)
    class_sheet.write(5, 0, "Category", Style4)
    class_sheet.write(5, 1, "Quantity", Style4)

    classified_summary = (get_classified_summary())
    row = 6
    for category, qty in classified_summary:
        class_sheet.write(row,0,category)
        class_sheet.write(row,1,qty)
        row += 1

    # =====================
    # UNCLASSIFIED SHEET
    # =====================
    unc_sheet = workbook.add_sheet("Unclassified")
    unc_sheet.write_merge(0, 0, 0, 1, "UnClassified Summary", Style0)
    unc_sheet.write(3, 0, f"Report Date : {date.today()}", Style1)
    unc_sheet.write(5, 0, "Block Name", Style4)

    unclassified = (get_unclassified_blocks())
    row = 6
    for item in unclassified:
        unc_sheet.write(row,0,item[0] )
        row += 1
    # ==========================================
    # POLYLINE SUMMARY WORKSHEET
    # ==========================================
    poly_sheet = workbook.add_sheet("Polyline Summary")

    # COLUMN WIDTHS
    poly_sheet.col(0).width = 12000
    poly_sheet.col(1).width = 5000
    poly_sheet.col(2).width = 6000
    poly_sheet.col(3).width = 6000

    # TITLE
    poly_sheet.write_merge(0, 0, 0, 3,"CAD MASTER - POLYLINE SUMMARY", Style0)

    # PROJECT INFORMATION
    poly_sheet.write(2, 0,f"Project : {project_name}",Style1)
    poly_sheet.write( 3, 0,f"Report Date : {date.today()}",Style1 )

    # COLUMN HEADERS
    headers = ["Layer Name","Effective Colour","Polyline Count","Total Length (m)"]

    for col, heading in enumerate(headers):
        poly_sheet.write(5,col,heading,Style4)

    # COLLECT QUANTITIES FROM ALL DRAWINGS
    combined_summary = {}
    drawings = get_all_drawings()
    for drawing in drawings:
        drawing_path = drawing[2]
        polylines = extract_lwpolylines(drawing_path)
        summary = polyline_summary(polylines)
        for key, data in summary.items():
            if key not in combined_summary:
                combined_summary[key] = {"count": 0,"length": 0.0}
            combined_summary[key]["count"] += data["count"]
            combined_summary[key]["length"] += data["length"]

    # WRITE RESULTS
    row = 6
    for (layer, colour), data in sorted(
            combined_summary.items()
    ):
        poly_sheet.write(
            row, 0, layer, Style2
        )
        poly_sheet.write(
            row, 1, colour, Style2
        )
        poly_sheet.write(
            row, 2, data["count"], Style2
        )
        # CONVERTING MM TO Meters
        length_m = data["length"] / 1000
        poly_sheet.write(row, 3, round(length_m, 2), Style2)
        row += 1
#START MAKING A FILE NAME
    today = date.today()
    date_string = (f"{today.year}"f"{today.month:02d}"f"{today.day:02d}")
    if not project_name:project_name = ("Unnamed_Project")
    project_name = (project_name.replace(" ", "_").replace("/", "_").replace("\\", "_"))
    report_name = (f"{project_name}_ "f"{date_string}_ "f"CADMaster_Report.xls")
    report_path = os.path.join("reports",report_name)
    workbook.save(report_path)
    return report_path