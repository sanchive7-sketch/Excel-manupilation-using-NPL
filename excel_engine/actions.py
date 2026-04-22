import xlwings as xw

def insert_column(sheet, after_col, new_col):
    headers = sheet.range("1:1").value
    idx = headers.index(after_col) + 1
    sheet.api.Columns(idx + 1).Insert()
    sheet.range((1, idx + 1)).value = new_col
    return f"Column {new_col} inserted"

def insert_row(sheet, row):
    sheet.api.Rows(row + 1).Insert()
    return f"Row inserted after {row}"

def delete_row(sheet, row):
    sheet.api.Rows(row).Delete()
    return f"Row {row} deleted"

def apply_formula(sheet, formula, col):
    last = sheet.range(f"{col}{sheet.cells.last_cell.row}").end("up").row
    sheet.range(f"{col}1").value = f"={formula}({col}2:{col}{last})"
    return f"{formula} applied"

def apply_format(sheet, entities):
    rng = sheet.used_range

    if "align" in entities:
        rng.api.HorizontalAlignment = {
            "left": -4131, "center": -4108, "right": -4152
        }[entities["align"]]

    if "font_size" in entities:
        rng.api.Font.Size = entities["font_size"]

    if "bold" in entities:
        rng.api.Font.Bold = True

    if "row_height" in entities:
        rng.api.Rows.RowHeight = entities["row_height"]

    if "col_width" in entities:
        rng.api.Columns.ColumnWidth = entities["col_width"]

    if "color" in entities:
        colors = {"red": 255, "yellow": 65535, "green": 5287936}
        rng.api.Interior.Color = colors.get(entities["color"], 0)

    if "border" in entities:
        for i in range(7, 13):
            rng.api.Borders(i).LineStyle = 1

    return "Formatting applied"
