# 💊 Medicine Prescription Verification System

A comprehensive system for verifying medicine prescriptions, checking drug interactions, and providing safety information using text input and PDF uploads.

## ✨ Features

- **📝 Text Input**: Direct text entry for prescription details
- **📄 PDF Upload**: Upload PDF files with selectable text
- **💊 Medicine Detection**: Automatic identification of medicines and dosages
- **⚠️ Interaction Checking**: Drug-drug interaction analysis
- **🔄 Alternatives**: Safe alternative medicine suggestions
- **🛡️ Safety Information**: Age restrictions, dosage warnings, and safety tips
- **📊 Processing Summary**: Detailed analysis results and metrics

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the System

```bash
python start_system.py
```

### 3. Access the Application

- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📋 Input Methods

### Text Input

- Type prescription details directly
- Include medicine names, dosages, and instructions
- Example: "Amoxicillin 500mg - Take twice daily"

### PDF Upload

- Upload PDF files with selectable text
- **Important**: PDFs must have selectable text (not scanned images)
- System extracts text and processes it automatically

## 🏗️ System Architecture

```
Frontend (Streamlit) ←→ Backend (FastAPI) ←→ Data Services
     ↓                      ↓                    ↓
  User Interface    API Endpoints        Medicine Database
  PDF Processing    Text Analysis       Interaction Service
  Results Display   Drug Extraction     Safety Database
```

## 📁 Project Structure

```
med-prescription-verify/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main API server
│   ├── nlp_utils.py        # Text processing and drug extraction
│   ├── medicine_info.py    # Medicine database management
│   ├── interaction_service.py # Drug interaction checking
│   └── drug_database.py    # Age and dosage verification
├── frontend/                # Streamlit frontend
│   └── app.py              # Main web application
├── data/                    # Data files
│   ├── medicines.csv        # Medicine information
│   ├── drug_interactions.csv # Drug interaction data
│   └── drug_data.csv       # Age and dosage restrictions
├── requirements.txt         # Python dependencies
├── start_system.py         # Automated startup script
├── test_text_system.py     # System testing script
└── README.md               # This file
```

## 🔧 How It Works

### 1. Text Processing

- **NER Pipeline**: Uses Hugging Face transformers for named entity recognition
- **Pattern Matching**: Fallback to regex patterns for medicine detection
- **Dosage Extraction**: Identifies dosages near medicine names

### 2. Medicine Recognition

- **Common Medicines**: 50+ pre-defined medicine names
- **Generic Detection**: Identifies capitalized words as potential medicines
- **Dosage Patterns**: Recognizes various dosage formats (mg, ml, tablets)

### 3. Safety Analysis

- **Drug Interactions**: Checks for known drug-drug interactions
- **Age Restrictions**: Verifies age-appropriate dosages
- **Alternative Suggestions**: Recommends safer alternatives

## 📊 Data Sources

### Medicine Database

- **Medicines**: Name, dosage range, side effects, warnings
- **Age Restrictions**: Minimum age requirements
- **Interactions**: Known drug interactions
- **Alternatives**: Safer alternative medicines

### Drug Interactions

- **Severity Levels**: High, medium, low risk interactions
- **Descriptions**: Detailed interaction explanations
- **Recommendations**: Safety recommendations

### Safety Database

- **Age Guidelines**: Age-based dosage recommendations
- **Maximum Dosages**: Safe dosage limits
- **Safety Tips**: General medication safety advice

## 🧪 Testing

### Test the System

```bash
# Test backend API
python test_text_system.py

# Test individual components
cd backend
python -m uvicorn main:app --reload
```

### Sample Test Cases

1. **Simple Prescription**: "Amoxicillin 500mg - Take twice daily"
2. **Multiple Medicines**: "Ibuprofen 400mg + Paracetamol 1000mg"
3. **Complex Prescription**: Multiple medicines with dosages and instructions

## 🛠️ Development

### Backend Development

```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development

```bash
cd frontend
streamlit run app.py --server.port 8501
```

### Adding New Medicines

1. Edit `data/medicines.csv`
2. Add medicine name, dosage, side effects, warnings
3. Restart the system

## 📝 API Endpoints

### POST /verify_prescription

Verify prescription from text input

**Request:**

```json
{
  "text": "Amoxicillin 500mg - Take twice daily"
}
```

**Response:**

```json
{
  "medicines": [...],
  "interactions": [...],
  "alternatives": [...],
  "age_dosage_warnings": [...],
  "safety_info": {...},
  "processing_summary": {...}
}
```

### GET /health

Health check endpoint

### GET /

API information

## 🔒 Security & Privacy

- **Local Processing**: All data processed locally
- **No External Storage**: No prescription data sent to external servers
- **Input Validation**: Comprehensive input validation and sanitization
- **Error Handling**: Graceful error handling without data exposure

## ⚠️ Medical Disclaimer

**This system is for educational and informational purposes only.**

- **Not Medical Advice**: Does not replace professional medical consultation
- **Accuracy**: While efforts are made to ensure accuracy, errors may occur
- **Professional Use**: Always consult healthcare professionals for medical decisions
- **Emergency**: For medical emergencies, contact emergency services immediately

## 🐛 Troubleshooting

### Common Issues

1. **No Medicines Detected**

   - Check spelling of medicine names
   - Ensure clear text format
   - Try different medicine names

2. **PDF Not Working**

   - Ensure PDF has selectable text (not scanned images)
   - Try copying text manually
   - Use text input mode instead

3. **System Won't Start**
   - Check Python version (3.8+ required)
   - Install dependencies: `pip install -r requirements.txt`
   - Check port availability (8000, 8501)

### Getting Help

1. **Check Logs**: Look at terminal output for error messages
2. **Test API**: Use `python test_text_system.py`
3. **Verify Dependencies**: Ensure all packages are installed
4. **Check Ports**: Ensure ports 8000 and 8501 are available

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational purposes. Please ensure compliance with local regulations regarding medical software.

## 🙏 Acknowledgments

- **Hugging Face**: Transformers library for NLP
- **FastAPI**: Modern web framework for APIs
- **Streamlit**: Rapid web app development
- **Medical Databases**: Public domain medical information

---

**💡 Pro Tip**: Start with simple text input to test the system, then try PDF uploads with text-based documents.
