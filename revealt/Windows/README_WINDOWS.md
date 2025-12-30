# 🧠 Revealt for Windows

**Professional File Type Analyzer - Detects Malware & File Spoofing**

## 🚀 Quick Start (3 Ways)

### Method 1: One-Click Install & Run ⭐ RECOMMENDED
1. **Download** all files to a folder
2. **Double-click** `INSTALL_AND_RUN.bat`
3. **Done!** GUI opens automatically

### Method 2: Manual Run
1. **Install Python** from [python.org](https://python.org/downloads) 
2. **Double-click** `Revealt.bat`
3. **Or run:** `python revealt_standalone.py`

### Method 3: PowerShell (Advanced)
1. **Right-click** `Revealt.ps1` 
2. **Select** "Run with PowerShell"

## 📁 Files Included

| File | Purpose |
|------|---------|
| `INSTALL_AND_RUN.bat` | ⭐ **Main installer** - Use this! |
| `revealt_standalone.py` | Complete GUI application |
| `Revealt.bat` | Windows batch launcher |
| `Revealt.ps1` | PowerShell launcher |

## 🛡️ What Revealt Detects

### ✅ **File Types Supported**
- **Images**: JPEG, PNG, GIF, BMP, WebP
- **Documents**: PDF, DOC, DOCX, RTF
- **Executables**: EXE, ELF, Mach-O ⚠️
- **Archives**: ZIP, RAR, GZIP, 7Z
- **Scripts**: Shell, PHP, HTML ⚠️

### 🚨 **Security Threats**
- **File Spoofing**: `malware.exe` → `photo.jpg`
- **Document Trojans**: `virus.exe` → `invoice.pdf`
- **Script Injection**: `backdoor.js` → `report.docx`
- **Polyglot Files**: Valid in multiple formats

## 🎨 GUI Features

### 🖥️ **Modern Interface**
- **Dark Theme** with color-coded risk levels
- **Drag & Drop** file selection
- **Real-time Analysis** with progress bar
- **Detailed Reports** with technical data

### 📊 **Risk Assessment**
- 🟢 **★☆☆☆☆** Low Risk (Images, Audio)
- 🟡 **★★★☆☆** Medium Risk (Documents)
- 🔴 **★★★★★** Critical Risk (Executables)

### 🛡️ **Security Actions**
- **Quarantine Button** for dangerous files
- **Mismatch Warnings** in red alerts
- **Technical Details**: Magic bytes, entropy, SHA256

## 🔍 Example Analysis

```
🔍 File Analysis: invoice.pdf
📄 Extension: PDF
🔬 Detected Type: JPEG
⚠️ MISMATCH DETECTED - POSSIBLE FILE SPOOFING
🔥 Risk Level: ★★★★★ CRITICAL
🛡️ [QUARANTINE] button available
```

## 🆘 Troubleshooting

### ❌ "Python not found"
1. Install Python from [python.org](https://python.org/downloads)
2. ✅ **Check "Add Python to PATH"** during install
3. Restart computer
4. Try again

### ❌ "Permission denied"
1. **Right-click** → "Run as administrator"
2. Or move files to Desktop/Documents

### ❌ GUI doesn't open
1. Open Command Prompt
2. Run: `python revealt_standalone.py`
3. Check error messages

## 🎯 Use Cases

### 🏢 **Business Security**
- Scan email attachments
- Verify downloaded files
- Check USB drive contents

### 🔒 **Personal Protection**
- Analyze suspicious files
- Verify file authenticity
- Detect malware disguises

### 🕵️ **Digital Forensics**
- File type verification
- Evidence analysis
- Malware investigation

## 📞 Support

If you encounter issues:
1. **Check** Python installation
2. **Run as administrator**
3. **Update** Python to latest version
4. **Contact** support with error messages

---

**🧠 Revealt** - *Revealing the true identity of files*

**Made for Windows 7/8/10/11** | **No internet required** | **Portable**