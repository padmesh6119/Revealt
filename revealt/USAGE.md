# 🧠 Revealt Usage Examples

## Basic File Analysis
```bash
# Analyze a single file
python revealt.py suspicious_file.pdf

# Scan entire directory
python revealt.py --scan /path/to/directory

# Verbose output
python revealt.py -v malware.jpg
```

## Example Outputs

### Legitimate File
```
🔍 File Analysis: document.pdf
📁 Path: /home/user/document.pdf
📏 Size: 245,760 bytes
🏷️  Extension: PDF
🔬 Detected Type: PDF
📝 Description: PDF Document
🧬 Magic Bytes: 25504446

🔥 Danger Level: ★★★☆☆ (Medium Risk)
💡 Risk Info: Document/Archive - can contain embedded threats
```

### Spoofed File (HIGH DANGER)
```
🔍 File Analysis: invoice.pdf
📁 Path: /home/user/invoice.pdf
📏 Size: 1,234 bytes
🏷️  Extension: PDF
🔬 Detected Type: JPEG
📝 Description: JPEG Image
🧬 Magic Bytes: FFD8FFE0

⚠️  MISMATCH DETECTED!
🚨 Extension says: PDF
🔍 Actually is: JPEG

🔥 Danger Level: ★★★★☆ (High Risk)
💡 Risk Info: Script file - high potential for malicious code

🛡️  Security Alert: Possible file spoofing detected!
   This could indicate malware disguising itself.
```

## Danger Level System

| Stars | Risk Level | Description |
|-------|------------|-------------|
| ★☆☆☆☆ | Low | Standard files (images, audio) |
| ★★☆☆☆ | Medium-Low | Common files, verify source |
| ★★★☆☆ | Medium | Documents/archives, can embed threats |
| ★★★★☆ | High | Scripts, high malicious potential |
| ★★★★★ | Critical | Executables, extreme caution required |

## Common Attack Patterns Detected

1. **Executable as Image**: `malware.exe` → `photo.jpg`
2. **Script as Document**: `virus.js` → `report.pdf`  
3. **Archive Bomb**: `bomb.zip` → `data.txt`
4. **Polyglot Files**: Valid in multiple formats

## Integration Examples

### Python Script
```python
from revealt import Revealt

revealt = Revealt()
result = revealt.analyze_file("suspicious.pdf")

if result['is_mismatch']:
    print("🚨 SECURITY ALERT!")
    quarantine_file(result['filepath'])
```

### Bash Script
```bash
#!/bin/bash
for file in /downloads/*; do
    python revealt.py "$file" | grep "MISMATCH" && echo "Quarantining $file"
done
```