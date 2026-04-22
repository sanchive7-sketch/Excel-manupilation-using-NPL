import re

def extract_entities(text):
    text = text.lower()
    e = {}

    # COLUMN
    m = re.search(r"insert column after (\w+) named (\w+)", text)
    if m:
        e["after_column"], e["new_column"] = m.groups()

    # ROW
    m = re.search(r"(insert|delete) row (\d+)", text)
    if m:
        e["row_action"], e["row_position"] = m.group(1), int(m.group(2))

    # FORMULA
    if "sum" in text:
        e["formula"] = "SUM"
    elif "average" in text or "avg" in text:
        e["formula"] = "AVERAGE"
    elif "count" in text:
        e["formula"] = "COUNT"

    m = re.search(r"column (\w+)", text)
    if m:
        e["target_column"] = m.group(1).upper()

    # FORMAT
    if "center" in text:
        e["align"] = "center"
    elif "left" in text:
        e["align"] = "left"
    elif "right" in text:
        e["align"] = "right"

    m = re.search(r"font size (\d+)", text)
    if m:
        e["font_size"] = int(m.group(1))

    if "bold" in text:
        e["bold"] = True

    m = re.search(r"row height (\d+)", text)
    if m:
        e["row_height"] = int(m.group(1))

    m = re.search(r"column width (\d+)", text)
    if m:
        e["col_width"] = int(m.group(1))

    m = re.search(r"color (\w+)", text)
    if m:
        e["color"] = m.group(1)

    if "border" in text:
        e["border"] = True

    return e
