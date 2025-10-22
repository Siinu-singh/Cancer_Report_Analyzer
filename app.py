import streamlit as st
import json
from utils.pdf_parser import process_pdf
from utils.rule_engine import process_report


def main():
    st.set_page_config(
        page_title="Cancer Report Analyzer",
        page_icon="",
        layout="centered"
    )
    
    st.title("Cancer Report Analyzer")
    st.markdown("Upload your PanTum® Detect report for automated analysis")
    
    uploaded_file = st.file_uploader(
        "Choose a PDF file", 
        type="pdf", 
        help="Upload your PanTum® Detect medical report"
    )

    if uploaded_file is not None:
        st.success(f"File uploaded: {uploaded_file.name}")
        
        if st.button("Analyze Report", type="primary", use_container_width=True):
            try:
                with st.spinner("Processing PDF..."):
                    extracted_text = process_pdf(uploaded_file)
                
                with st.spinner("Analyzing results..."):
                    result = process_report(extracted_text)
                
                display_results(result)
                
            except Exception as e:
                st.error(f"Error processing PDF: {str(e)}")
                st.info("Please ensure the file is a valid PanTum® Detect report.")


def display_results(result):
    """Display analysis results in a clean, professional format."""
    prediction = result['prediction']
    
    # Main result display
    st.markdown("---")
    if prediction == "POSITIVE":
        st.error(f"**POSITIVE** - Cancer biomarkers detected")
    elif prediction == "NEGATIVE":
        st.success(f"**NEGATIVE** - No cancer biomarkers detected")
    else:
        st.warning(f"**{prediction}** - Analysis incomplete")
    
    st.info(f"**Analysis:** {result['reason']}")
    
    # Display extracted scores
    st.subheader("Biomarker Scores")
    scores = result['scores']
    
    col1, col2, col3 = st.columns(3)
    with col1:
        apo10_value = scores['apo10'] if scores['apo10'] is not None else "Not Found"
        st.metric("Apo10 Score", apo10_value)
    with col2:
        tktl1_value = scores['tktl1'] if scores['tktl1'] is not None else "Not Found"
        st.metric("TKTL1 Score", tktl1_value)
    with col3:
        pantum_value = scores['pantum_total'] if scores['pantum_total'] is not None else "Not Found"
        st.metric("PanTum Total", pantum_value, help="Primary classification score")

    # Classification rule
    st.subheader("Classification Rule")
    st.info(result['rule_applied'])
    
      # Download results
    st.subheader("Export Results")
    result_json = json.dumps(result, indent=2)
    st.download_button(
        label="Download Analysis Report (JSON)",
        data=result_json,
        file_name=f"pantum_analysis_{prediction.lower()}.json",
        mime="application/json",
        use_container_width=True
    )


if __name__ == "__main__":
    main()