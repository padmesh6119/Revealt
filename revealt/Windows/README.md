# 🧠 Revealt GUI - Windows Edition

**Beautiful desktop application for file type verification**

## Features
- 🎨 **Modern Dark UI** - Sleek interface with color-coded risk levels
- 📁 **Drag & Drop** - Easy file selection
- ⚡ **Real-time Analysis** - Instant results with progress indication
- 🛡️ **Quarantine System** - One-click isolation of suspicious files
- 🔍 **Detailed Reports** - Magic bytes, entropy, hash analysis

## Quick Start

### Option 1: Run Executable (Recommended)
1. Double-click `Revealt.exe`
2. Click "📁 SELECT FILE"
3. Choose any file to analyze
4. Get instant results!

### Option 2: Build from Source
```bash
cd Windows
python build.py
```

## Interface Overview

### Welcome Screen
- Clean dark interface with feature highlights
- File selection button prominently displayed

### Analysis Results
- **File Information**: Extension, detected type, size
- **Security Status**: Mismatch warnings in red
- **Risk Assessment**: Color-coded danger levels
- **Technical Details**: Magic bytes, entropy, SHA256 hash
- **Actions**: Quarantine button for high-risk files

## Risk Level Colors
- 🟢 **Green**: Low risk (1-2 stars)
- 🟡 **Yellow**: Medium risk (3 stars)  
- 🔴 **Red**: High risk (4 stars)
- 🟣 **Purple**: Critical risk (5 stars)

## Example Detections

### Normal File
```
📄 Extension: PDF
🔬 Detected Type: PDF
🔥 Risk Level: ★★★☆☆ MEDIUM RISK
```

### Spoofed File (DANGER!)
```
⚠️ MISMATCH DETECTED - POSSIBLE FILE SPOOFING
📄 Extension: JPG
🔬 Detected Type: EXE
🔥 Risk Level: ★★★★★ CRITICAL
🛡️ [QUARANTINE] button available
```

## Distribution
- **Revealt.exe**: Standalone executable (no Python required)
- **Size**: ~15MB (includes Python runtime)
- **Compatibility**: Windows 7/8/10/11
- **Dependencies**: None (fully self-contained)

## Security Features
- Detects file extension spoofing
- Identifies malware disguises
- Magic number verification
- Entropy analysis for packed files
- SHA256 fingerprinting
- Safe quarantine system