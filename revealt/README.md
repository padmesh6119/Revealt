# 🧠 Revealt

**Revealing the true identity of files through magic number analysis**

Revealt detects file spoofing by comparing actual file signatures (magic numbers) against file extensions. Essential for malware detection and forensic analysis.

## Features
- ✅ Detects 100+ file types by magic numbers
- ⚠️ Flags extension/content mismatches
- 🔥 Risk assessment with danger levels
- 📊 Detailed file analysis reports
- 🛡️ Malware detection capabilities

## Quick Start
```bash
python revealt.py suspicious_file.pdf
python revealt.py --scan /path/to/directory
```

## Example Output
```
File: invoice.pdf
Extension: PDF
Actual Type: JPEG Image
⚠️ MISMATCH DETECTED
Danger Level: ★★★★☆ (High Risk)
Description: Possible file spoofing - malware often disguises as documents
```