import streamlit as st
import requests
import json
import pandas as pd
from io import StringIO
import PyPDF2
import io
import os

# Page configuration
st.set_page_config(
    page_title="Medicine Prescription Verification System",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS for modern, attractive styling
st.markdown("""
<style>
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1rem;
    }
    
    /* Enhanced Header */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2.5rem;
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(45deg, rgba(255,255,255,0.1) 0%, transparent 50%, rgba(255,255,255,0.1) 100%);
        animation: shimmer 3s ease-in-out infinite;
    }
    
    @keyframes shimmer {
        0%, 100% { transform: translateX(-100%); }
        50% { transform: translateX(100%); }
    }
    
    .main-header h1 {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .main-header p {
        font-size: 1.2rem;
        opacity: 0.9;
        font-weight: 300;
    }
    
    /* Enhanced Cards */
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 1.5rem;
        border-radius: 16px;
        border: none;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        margin: 0.75rem 0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.15);
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 0 2px 2px 0;
    }
    
    /* Enhanced Medicine Cards */
    .medicine-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 2rem;
        border-radius: 20px;
        border: none;
        margin: 1.5rem 0;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .medicine-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 20px 50px rgba(0,0,0,0.12);
    }
    
    .medicine-card::after {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 100px;
        height: 100px;
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.1) 0%, rgba(118, 75, 162, 0.1) 100%);
        border-radius: 50%;
        transform: translate(30px, -30px);
    }
    
    /* Enhanced Interaction Warnings */
    .interaction-warning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        border: none;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 25px rgba(255, 193, 7, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .interaction-warning::before {
        content: '⚠️';
        position: absolute;
        top: -10px;
        right: -10px;
        font-size: 3rem;
        opacity: 0.1;
        transform: rotate(15deg);
    }
    
    .interaction-warning h4 {
        color: #856404;
        margin-bottom: 1rem;
        font-weight: 600;
    }
    
    /* Enhanced Safety Tips */
    .safety-tips {
        background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
        border: none;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 25px rgba(13, 202, 240, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .safety-tips::before {
        content: '🔒';
        position: absolute;
        top: -10px;
        right: -10px;
        font-size: 3rem;
        opacity: 0.1;
        transform: rotate(-15deg);
    }
    
    .safety-tips h4 {
        color: #0c5460;
        margin-bottom: 1rem;
        font-weight: 600;
    }
    
    /* Enhanced Home Remedies */
    .home-remedies {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border: none;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        box-shadow: 0 8px 25px rgba(40, 167, 69, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .home-remedies::before {
        content: '🏠';
        position: absolute;
        top: -10px;
        right: -10px;
        font-size: 3rem;
        opacity: 0.1;
        transform: rotate(15deg);
    }
    
    .home-remedies h4 {
        color: #155724;
        margin-bottom: 1rem;
        font-weight: 600;
    }
    
    /* Enhanced Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        color: white;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    /* Enhanced Sidebar */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8f9fa 0%, #e9ecef 100%);
        border-right: 2px solid rgba(102, 126, 234, 0.1);
    }
    
    /* Enhanced Text Areas */
    .stTextArea > div > div > textarea {
        border-radius: 12px;
        border: 2px solid #e9ecef;
        transition: all 0.3s ease;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Enhanced File Uploader */
    .stFileUploader > div {
        border-radius: 12px;
        border: 2px dashed #667eea;
        background: rgba(102, 126, 234, 0.05);
        transition: all 0.3s ease;
    }
    
    .stFileUploader > div:hover {
        border-color: #764ba2;
        background: rgba(118, 75, 162, 0.05);
    }
    
    /* Enhanced Expanders */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 12px;
        border: none;
        padding: 1rem 1.5rem;
        font-weight: 600;
        color: #495057;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, #e9ecef 0%, #dee2e6 100%);
        transform: translateX(5px);
    }
    
    /* Enhanced Metrics */
    .css-1wivap2 {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        border: none;
    }
    
    /* Enhanced Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #2c3e50;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* Enhanced Lists */
    ul, ol {
        padding-left: 1.5rem;
    }
    
    li {
        margin-bottom: 0.5rem;
        line-height: 1.6;
    }
    
    /* Enhanced Success/Error Messages */
    .stSuccess {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border-radius: 12px;
        border: none;
        padding: 1rem 1.5rem;
        box-shadow: 0 4px 15px rgba(40, 167, 69, 0.2);
    }
    
    .stError {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        border-radius: 12px;
        border: none;
        padding: 1rem 1.5rem;
        box-shadow: 0 4px 15px rgba(220, 53, 69, 0.2);
    }
    
    .stWarning {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        border-radius: 12px;
        border: none;
        padding: 1rem 1.5rem;
        box-shadow: 0 4px 15px rgba(255, 193, 7, 0.2);
    }
    
    /* Enhanced Footer */
    .footer {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        margin-top: 3rem;
        box-shadow: 0 10px 40px rgba(44, 62, 80, 0.3);
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 2rem;
        }
        
        .main-header {
            padding: 2rem 1rem;
        }
        
        .metric-card, .medicine-card {
            margin: 0.5rem 0;
        }
    }
    
    /* Smooth Scrolling */
    html {
        scroll-behavior: smooth;
    }
    
    /* Enhanced Focus States */
    *:focus {
        outline: 2px solid #667eea;
        outline-offset: 2px;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown("""
<div class="main-header">
    <h1>💊 Medicine Prescription Verification System</h1>
    <p>Verify prescriptions, check interactions, and get safety information</p>
</div>
""", unsafe_allow_html=True)

def extract_text_from_file(uploaded_file):
    """Extract text from PDF and text files"""
    try:
        file_extension = uploaded_file.name.lower().split('.')[-1]
        
        if file_extension == 'pdf':
            # Extract text from PDF
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            text = ""
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            
            if not text.strip():
                st.warning("⚠️ PDF appears to contain no selectable text. It might be a scanned image.")
                st.info("💡 Try using text input mode or ensure the PDF has selectable text.")
                return None, "PDF (No text)"
            
            return text.strip(), "PDF"
            
        elif file_extension == 'txt':
            # Extract text from text file
            try:
                # Try UTF-8 first
                text = uploaded_file.read().decode('utf-8')
            except UnicodeDecodeError:
                try:
                    # Try with different encoding
                    uploaded_file.seek(0)  # Reset file pointer
                    text = uploaded_file.read().decode('latin-1')
                except:
                    st.error("❌ Unable to read text file. Encoding issues detected.")
                    return None, "Text File (Encoding Error)"
            
            if not text.strip():
                st.warning("⚠️ Text file appears to be empty.")
                return None, "Text File (Empty)"
            
            return text.strip(), "Text File"
            
        else:
            st.error(f"❌ Unsupported file type: {file_extension}")
            st.info("✅ Supported formats: PDF, TXT")
            return None, None
            
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")
        st.warning("💡 Try using text input mode instead.")
        return None, None

def display_results(result, original_text):
    """Display verification results"""
    
    # Processing summary
    if 'processing_summary' in result:
        summary = result['processing_summary']
        st.header("📊 Processing Summary")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Medicines Found", summary.get('medicines_found', 0))
        with col2:
            st.metric("Interactions Found", summary.get('interactions_found', 0))
        with col3:
            st.metric("Processing Time", f"{summary.get('processing_time_ms', 0)}ms")
    
    # Extracted text preview
    if 'extracted_text' in result:
        st.header("📝 Extracted Information")
        st.text_area("Processed text:", result['extracted_text'], height=100, disabled=True)
    
    # Medicines found
    if 'medicines' in result and result['medicines']:
        st.header("💊 Medicines Detected")
        
        for i, medicine in enumerate(result['medicines']):
            with st.expander(f"💊 {medicine['name']} - {medicine['dosage']}", expanded=True):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown(f"**Medicine:** {medicine['name']}")
                    st.markdown(f"**Dosage:** {medicine['dosage']}")
                    st.markdown(f"**Side Effects:** {medicine['side_effects']}")
                    st.markdown(f"**Warnings:** {medicine['warnings']}")
                
                with col2:
                    st.markdown(f"**Age Restriction:** {medicine['age_restriction']}")
                    st.markdown(f"**Interactions:** {', '.join(medicine['interactions']) if medicine['interactions'] else 'None'}")
                    st.markdown(f"**Alternatives:** {', '.join(medicine['alternatives']) if medicine['alternatives'] else 'None'}")
    
    # Drug interactions
    if 'interactions' in result and result['interactions']:
        st.header("⚠️ Drug Interactions")
        
        for interaction in result['interactions']:
            st.markdown(f"""
            <div class="interaction-warning">
                <h4>⚠️ {interaction['drug1']} + {interaction['drug2']}</h4>
                <p><strong>Severity:</strong> {interaction['severity']}</p>
                <p><strong>Description:</strong> {interaction['description']}</p>
                <p><strong>Recommendation:</strong> {interaction['recommendation']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Alternatives
    if 'alternatives' in result and result['alternatives']:
        st.header("🔄 Alternative Medicines")
        
        for alt in result['alternatives']:
            st.markdown(f"""
            <div class="medicine-card">
                <h4>💊 {alt['name']}</h4>
                <p><strong>Reason:</strong> {alt['reason']}</p>
                <p><strong>Dosage:</strong> {alt['dosage']}</p>
                <p><strong>Notes:</strong> {alt['notes']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Safety information
    if 'safety_info' in result:
        st.header("🛡️ Safety Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="safety-tips">
                <h4>🔒 Safety Tips</h4>
                <ul>
                    <li>Take medicines exactly as prescribed</li>
                    <li>Don't skip doses or double up</li>
                    <li>Store medicines properly</li>
                    <li>Check expiration dates</li>
                    <li>Keep medicines out of reach of children</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="home-remedies">
                <h4>🏠 Home Care</h4>
                <ul>
                    <li>Rest when needed</li>
                    <li>Stay hydrated</li>
                    <li>Eat a balanced diet</li>
                    <li>Monitor for side effects</li>
                    <li>Contact doctor if concerned</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
    
    # Age and dosage warnings
    if 'age_dosage_warnings' in result and result['age_dosage_warnings']:
        st.header("⚠️ Age & Dosage Warnings")
        
        for warning in result['age_dosage_warnings']:
            st.warning(f"**{warning['type']}:** {warning['message']}")
    
    # If no medicines found
    if 'medicines' not in result or not result['medicines']:
        st.warning("""
        **No medicines detected in the prescription.**
        
        **Possible reasons:**
        - Medicine names not recognized
        - Text format unclear
        - File processing issues
        
        **Solutions:**
        - Check spelling of medicine names
        - Use text input mode for clarity
        - Ensure file has readable text content
        """)

# Sidebar
with st.sidebar:
    st.header("📋 Input Options")
    
    input_method = st.radio(
        "Choose input method:",
        ["📝 Text Input", "📄 File Upload"]
    )
    
    st.markdown("---")
    st.header("💡 Tips for Best Results")
    
    if input_method == "📝 Text Input":
        st.markdown("""
        **Text Input Tips:**
        - Include medicine names clearly
        - Specify dosages (e.g., 500mg, 10ml)
        - Mention frequency (daily, twice daily)
        - Include any special instructions
        """)
    else:
        st.markdown("""
        **File Upload Tips:**
        - **PDF**: Ensure text is selectable (not scanned images)
        - **Text**: Plain text files work well
        - **All formats**: Ensure good text quality and readability
        """)
    
    st.markdown("---")
    st.header("🔧 Troubleshooting")
    st.markdown("""
    **Common Issues:**
    - **No medicines detected**: Check spelling and format
    - **File not working**: Try different file format
    - **Poor results**: Use text input mode as backup
    
    **Need Help?**
    - Check file format compatibility
    - Ensure text is readable
    - Use text input mode for testing
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📋 Prescription Input")
    
    if input_method == "📝 Text Input":
        prescription_text = st.text_area(
            "Enter prescription details:",
            height=200,
            placeholder="Example:\nAmoxicillin 500mg - Take twice daily\nIbuprofen 400mg - Take every 6 hours as needed"
        )
        
        if st.button("🔍 Verify Prescription", type="primary"):
            if prescription_text.strip():
                with st.spinner("Analyzing prescription..."):
                    # Send to backend
                    response = requests.post(
                        "http://localhost:8000/verify_prescription",
                        json={"text": prescription_text}
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        display_results(result, prescription_text)
                    else:
                        st.error(f"Error: {response.status_code}")
                        st.error(response.text)
            else:
                st.warning("Please enter prescription details.")
    
    else:  # File Upload
        uploaded_file = st.file_uploader(
            "Upload prescription file:",
            type=['pdf', 'txt'],
            help="Upload PDF or text file with prescription details"
        )
        
        if uploaded_file is not None:
            try:
                # Extract text from file
                extracted_text, file_type = extract_text_from_file(uploaded_file)
                
                if extracted_text and extracted_text.strip():
                    st.success(f"✅ {file_type} processed successfully!")
                    st.text_area("Extracted text:", extracted_text, height=150, disabled=True)
                    
                    if st.button("🔍 Verify Prescription", type="primary"):
                        with st.spinner("Analyzing prescription..."):
                            # Send to backend
                            response = requests.post(
                                "http://localhost:8000/verify_prescription",
                                json={"text": extracted_text}
                            )
                            
                            if response.status_code == 200:
                                result = response.json()
                                display_results(result, extracted_text)
                            else:
                                st.error(f"Error: {response.status_code}")
                                st.error(response.text)
                else:
                    st.error("❌ No text could be extracted from the file.")
                    st.warning("""
                    **Possible reasons:**
                    - File contains scanned images (not text)
                    - File is password protected
                    - File has no readable text content
                    
                    **Solution:** Try copying text manually or use text input mode.
                    """)
                    
            except Exception as e:
                st.error(f"Error processing file: {str(e)}")
                st.warning("Try using text input mode instead.")

# Enhanced Footer
st.markdown("""
<div class="footer">
    <p>💊 Medicine Prescription Verification System | Built with Streamlit & FastAPI</p>
    <p><small>⚠️ This system is for educational purposes only. Always consult healthcare professionals for medical advice.</small></p>
</div>
""", unsafe_allow_html=True)
