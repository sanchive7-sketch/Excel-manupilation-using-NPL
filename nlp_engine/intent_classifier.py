def get_intent(text):
    text = text.lower()

    if "insert" in text and "column" in text:
        return "INSERT_COLUMN"
    if "insert" in text and "row" in text:
        return "INSERT_ROW"
    if "delete" in text and "row" in text:
        return "DELETE_ROW"
    if any(w in text for w in ["sum", "average", "avg", "count", "if"]):
        return "FORMULA"
    if any(w in text for w in ["align", "font", "size", "bold", "color", "border", "height", "width"]):
        return "FORMAT"

    return "UNKNOWN"




