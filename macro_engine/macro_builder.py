from excel_engine.actions import *

def execute_intent(intent, entities, controller):

    if intent == "INSERT_COLUMN":
        return insert_column(controller.sheet,
                             entities["after_column"],
                             entities["new_column"])

    if intent == "INSERT_ROW":
        return insert_row(controller.sheet, entities["row_position"])

    if intent == "DELETE_ROW":
        return delete_row(controller.sheet, entities["row_position"])

    if intent == "FORMULA":
        return apply_formula(controller.sheet,
                             entities["formula"],
                             entities["target_column"])

    if intent == "FORMAT":
        return apply_format(controller.sheet, entities)

    return "Command not supported"
