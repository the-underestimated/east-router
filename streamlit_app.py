import streamlit as st
import pandas as pd
import functions as fn
import numpy as np

st.title("Readiness Chat Maker by Gz.")

with st.sidebar:
    st.title("Procedures and Notes")
    with st.popover("Patch Notes v1.0.0"):
        st.write("Initial release of East Route-r by Gz.")
    st.subheader("App usage procedures:")
    st.write("1. Download the GSS Daily Report WG from the GSS SharePoint site by clicking the 'File' tab, then 'Create a Copy', then 'Download a Copy'.")
    st.write("2. Upload the downloaded .xlsx file using the file uploader below.")
    st.write("3. Copy and paste the east route aircraft list to the input")
    st.write("4. Click the 'Process the Data!' button to process the data and generate the readiness report.")
    st.write("5. The generated report will be displayed below the button. You can copy and paste it into your chat application.")

dataRaw = st.file_uploader("Choose File .xlsx from GSS Daily Report WG", type='xlsx')
textACEastRoute = st.text_area("Copy and paste east route AC Ops Chat here")

if dataRaw is not None:
    if st.button("Process the Data!", type="primary"): 
        try:
            a


            st.divider()
            st.header("Generated Report")
            st.code(finalReport, language='markdown')

        except Exception as errorCode:
            st.error(f"Error: {errorCode}")