# 🚀 Quick Start Guide - Text-Only Prescription Verification

## ⚡ Get Started in 3 Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the System

#### **Option A: Automated Startup (Recommended)**
```bash
python start_system.py
```

#### **Option B: Manual Startup (Two Terminals)**
**Terminal 1 - Backend:**
```bash
python start_backend.py
```

**Terminal 2 - Frontend:**
```bash
python start_frontend.py
```

### 3. Open Your Browser
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000

## 📋 How to Use

### Option 1: Text Input (Recommended for testing)
1. Select "📝 Text Input" in the sidebar
2. Type your prescription details:
   ```
   Amoxicillin 500mg - Take twice daily
   Ibuprofen 400mg - Take every 6 hours as needed
   ```
3. Click "🔍 Verify Prescription"
4. Review the results

### Option 2: File Upload
1. Select "📄 File Upload" in the sidebar
2. Upload one of these file types:
   - **PDF files** (.pdf) - with selectable text (not scanned images)
   - **Text files** (.txt) - Plain text files
3. Click "🔍 Verify Prescription"
4. Review the results

## 📁 Supported File Formats

### ✅ **PDF Files (.pdf)**
- **Best for**: Digital prescriptions, medical documents
- **Requirements**: Text must be selectable (not scanned images)
- **Tips**: Use PDFs created from Word/other text editors

### ✅ **Text Files (.txt)**
- **Best for**: Simple prescription lists, notes
- **Requirements**: Plain text format
- **Tips**: Use UTF-8 encoding for best compatibility

### ❌ **Unsupported Formats**
- Scanned images (JPG, PNG)
- Word documents (.doc, .docx)
- Password-protected files
- Corrupted or damaged files

## 💊 Sample Prescriptions to Test

### Simple Prescription
```
Amoxicillin 500mg - Take twice daily
```

### Multiple Medicines
```
Ibuprofen 400mg - Take every 6 hours
Paracetamol 1000mg - Take as needed
```

### Complex Prescription
```
Simvastatin 20mg - Take once daily
Metformin 500mg - Take twice daily with meals
Aspirin 100mg - Take once daily
```

## 🔍 What You'll See

- **💊 Medicines Detected**: Names, dosages, side effects, warnings
- **⚠️ Drug Interactions**: Potential conflicts between medicines
- **🔄 Alternatives**: Safer alternative medicines
- **🛡️ Safety Information**: Age restrictions and dosage warnings
- **📊 Processing Summary**: Analysis metrics and timing

## 🧪 Test the System

### Quick Test
```bash
python test_text_system.py
```

### File Processing Test
```bash
python test_file_processing.py
```

### Manual API Test
```bash
curl -X POST "http://localhost:8000/verify_prescription" \
     -H "Content-Type: application/json" \
     -d '{"text": "Amoxicillin 500mg - Take twice daily"}'
```

## 🐛 Common Issues & Solutions

### Issue: "No medicines detected"
**Solution**: 
- Check spelling of medicine names
- Use generic names (e.g., "Amoxicillin" not "Amoxil")
- Include dosage information

### Issue: "Cannot connect to backend"
**Solution**:
- Ensure backend is running: `python start_backend.py`
- Check if port 8000 is available

### Issue: "Streamlit not loading"
**Solution**:
- Ensure frontend is running: `python start_frontend.py`
- Check if port 8501 is available

### Issue: "File not working"
**Solutions**:
- **PDF**: Ensure text is selectable (not scanned images)
- **Text**: Check file encoding (use UTF-8)
- Try copying text manually
- Use text input mode instead

### Issue: "ModuleNotFoundError: No module named 'medicine_info'"
**Solution**:
- Make sure you're running from the project root directory
- Use the provided startup scripts: `python start_backend.py`

## 🎯 Best Practices

### For Best Results:
1. **Use clear medicine names**: Generic names work better than brand names
2. **Include dosages**: Specify mg, ml, tablets, etc.
3. **Add instructions**: Frequency, timing, special instructions
4. **Test with simple text first**: Start with basic prescriptions

### File Format Best Practices:
1. **PDF**: Use digital PDFs, avoid scanned documents
2. **Text**: Use UTF-8 encoding, avoid special characters

### Text Format Examples:
```
✅ Good: "Amoxicillin 500mg - Take twice daily"
✅ Good: "Ibuprofen 400mg every 6 hours"
❌ Avoid: "Take amox 500 twice a day"
❌ Avoid: "Amox 500 bid"
```

## 🆘 Need Help?

1. **Check the logs**: Look at terminal output for error messages
2. **Test the API**: Use the test script to verify functionality
3. **Check dependencies**: Ensure all packages are installed
4. **Verify ports**: Make sure ports 8000 and 8501 are free

## 📱 System Requirements

- **Python**: 3.8 or higher
- **Memory**: 4GB RAM minimum
- **Storage**: 2GB free space
- **Browser**: Modern web browser (Chrome, Firefox, Safari, Edge)

## 🔄 Restart the System

If you need to restart:

### Automated Mode:
1. Press `Ctrl+C` in the terminal
2. Run `python start_system.py` again

### Manual Mode:
1. Press `Ctrl+C` in both terminals
2. Run `python start_backend.py` in Terminal 1
3. Run `python start_frontend.py` in Terminal 2

## 💡 Pro Tips

- **Start simple**: Test with basic prescriptions first
- **Use text input**: More reliable than file upload for testing
- **Check spelling**: Medicine names must be spelled correctly
- **Include context**: Dosage and frequency information helps accuracy
- **Use startup scripts**: They handle directory changes automatically
- **Test file formats**: Try different file types to see which works best

## 🚨 Troubleshooting Startup Issues

### If automated startup fails:
1. Try manual startup with separate terminals
2. Check if ports are already in use
3. Ensure you're in the project root directory

### If backend won't start:
1. Check Python version: `python --version`
2. Verify dependencies: `pip list | grep fastapi`
3. Try manual startup: `python start_backend.py`

### If frontend won't start:
1. Check if backend is running first
2. Verify Streamlit: `pip list | grep streamlit`
3. Try manual startup: `python start_frontend.py`

### If file upload fails:
1. Check file format compatibility
2. Ensure file has readable text content
3. Try text input mode as backup
4. Check file size (avoid very large files)

---

**🎉 You're ready to go!** Start with a simple prescription and explore the system's capabilities.
