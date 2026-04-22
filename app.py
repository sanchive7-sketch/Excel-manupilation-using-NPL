import streamlit as st
from excel_engine.controller import ExcelController
from nlp_engine.intent_classifier import get_intent
from nlp_engine.entity_extractor import extract_entities
from macro_engine.macro_builder import execute_intent

st.title("NLP Excel Automation")

command = st.text_input("Excel Command")

if st.button("Execute"):
    controller = ExcelController()
    intent = get_intent(command)
    entities = extract_entities(command)

    st.write("Intent:", intent)
    st.write("Entities:", entities)

    result = execute_intent(intent, entities, controller)
    st.success(result)
