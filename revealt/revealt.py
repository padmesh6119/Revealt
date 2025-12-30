#!/usr/bin/env python3
"""
🧠 Revealt - File Type Verification Tool
Detects file spoofing by analyzing magic numbers vs extensions
"""

import os
import sys
import argparse
import hashlib
import math
import json
from pathlib import Path
from typing import Dict, Tuple, Optional

class FileSignatures:
    """Magic number database with danger levels"""
    
    SIGNATURES = {
        # Images
        b'\xFF\xD8\xFF': ('JPEG', 'JPEG Image', 2),
        b'\x89\x50\x4E\x47': ('PNG', 'PNG Image', 1),
        b'\x47\x49\x46\x38': ('GIF', 'GIF Image', 1),
        b'\x42\x4D': ('BMP', 'Bitmap Image', 1),
        b'\x00\x00\x01\x00': ('ICO', 'Icon File', 1),
        b'\x52\x49\x46\x46': ('WEBP', 'WebP Image', 1),
        
        # Documents
        b'\x25\x50\x44\x46': ('PDF', 'PDF Document', 3),
        b'\xD0\xCF\x11\xE0': ('DOC', 'MS Office Document', 3),
        b'\x50\x4B\x03\x04': ('DOCX', 'Office Open XML', 3),
        b'\x7B\x5C\x72\x74': ('RTF', 'Rich Text Format', 2),
        
        # Executables (HIGH RISK)
        b'\x4D\x5A': ('EXE', 'Windows Executable', 5),
        b'\x7F\x45\x4C\x46': ('ELF', 'Linux Executable', 5),
        b'\xCA\xFE\xBA\xBE': ('MACH', 'macOS Executable', 5),
        b'\xFE\xED\xFA\xCE': ('MACH64', 'macOS 64-bit Executable', 5),
        
        # Archives
        b'\x50\x4B\x03\x04': ('ZIP', 'ZIP Archive', 3),
        b'\x52\x61\x72\x21': ('RAR', 'RAR Archive', 3),
        b'\x1F\x8B\x08': ('GZIP', 'GZIP Archive', 2),
        b'\x42\x5A\x68': ('BZIP2', 'BZIP2 Archive', 2),
        b'\x37\x7A\xBC\xAF': ('7Z', '7-Zip Archive', 3),
        
        # Scripts (MEDIUM-HIGH RISK)
        b'\x23\x21': ('SCRIPT', 'Shell Script', 4),
        b'\x3C\x3F\x70\x68': ('PHP', 'PHP Script', 4),
        b'\x3C\x68\x74\x6D': ('HTML', 'HTML Document', 2),
        
        # Media
        b'\x00\x00\x00\x18\x66\x74\x79\x70': ('MP4', 'MP4 Video', 1),
        b'\x49\x44\x33': ('MP3', 'MP3 Audio', 1),
        b'\xFF\xFB': ('MP3', 'MP3 Audio', 1),
        b'\x4F\x67\x67\x53': ('OGG', 'OGG Audio', 1),
        b'\x52\x49\x46\x46': ('WAV', 'WAV Audio', 1),
        
        # Fonts
        b'\x00\x01\x00\x00': ('TTF', 'TrueType Font', 1),
        b'\x4F\x54\x54\x4F': ('OTF', 'OpenType Font', 1),
        
        # Database
        b'\x53\x51\x4C\x69': ('SQLITE', 'SQLite Database', 2),
        
        # Virtual Machine
        b'\x4B\x44\x4D': ('VMDK', 'VMware Disk', 2),
        b'\x76\x68\x64\x78': ('VHDX', 'Hyper-V Disk', 2),
    }
    
    DANGER_LEVELS = {
        1: "★☆☆☆☆ (Low Risk)",
        2: "★★☆☆☆ (Medium-Low Risk)", 
        3: "★★★☆☆ (Medium Risk)",
        4: "★★★★☆ (High Risk)",
        5: "★★★★★ (Critical Risk)"
    }
    
    RISK_DESCRIPTIONS = {
        1: "Standard file type - minimal security concern",
        2: "Common file type - verify source if unexpected",
        3: "Document/Archive - can contain embedded threats",
        4: "Script file - high potential for malicious code",
        5: "Executable file - extreme caution required"
    }

class Revealt:
    def __init__(self):
        self.signatures = FileSignatures()
    
    def hash_file(self, filepath: str) -> str:
        """Calculate SHA256 hash of file"""
        h = hashlib.sha256()
        try:
            with open(filepath, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b''):
                    h.update(chunk)
            return h.hexdigest()
        except Exception:
            return "ERROR"
    
    def calculate_entropy(self, data: bytes) -> float:
        """Calculate Shannon entropy of data"""
        if not data:
            return 0.0
        freq = [0] * 256
        for byte in data:
            freq[byte] += 1
        entropy = 0.0
        for f in freq:
            if f > 0:
                p = f / len(data)
                entropy -= p * math.log2(p)
        return round(entropy, 2)
    
    def read_magic_bytes(self, filepath: str, max_bytes: int = 16, deep: bool = False) -> bytes:
        """Read first bytes of file for magic number detection"""
        try:
            size = 4096 if deep else max_bytes
            with open(filepath, 'rb') as f:
                return f.read(size)
        except Exception as e:
            return b''
    
    def detect_file_type(self, magic_bytes: bytes) -> Tuple[Optional[str], Optional[str], int]:
        """Detect file type from magic bytes"""
        for signature, (file_type, description, danger) in self.signatures.SIGNATURES.items():
            if magic_bytes.startswith(signature):
                return file_type, description, danger
        return None, "Unknown file type", 0
    
    def get_extension_type(self, filepath: str) -> str:
        """Extract and normalize file extension"""
        ext = Path(filepath).suffix.lower().lstrip('.')
        if not ext:
            return "NO_EXTENSION"
        return ext.upper()
    
    def analyze_file(self, filepath: str, deep: bool = False, include_hash: bool = False, include_entropy: bool = False) -> Dict:
        """Complete file analysis with mismatch detection"""
        if not os.path.exists(filepath):
            return {"error": "File not found"}
        
        magic_bytes = self.read_magic_bytes(filepath, deep=deep)
        if not magic_bytes:
            return {"error": "Cannot read file"}
        
        detected_type, description, danger_level = self.detect_file_type(magic_bytes)
        extension_type = self.get_extension_type(filepath)
        
        # Check for mismatch
        is_mismatch = False
        if detected_type and extension_type != "NO_EXTENSION":
            # Handle special cases
            if detected_type == "ZIP" and extension_type in ["DOCX", "XLSX", "PPTX", "APK", "JAR"]:
                is_mismatch = False  # Office files are ZIP-based
            elif detected_type == "WEBP" and extension_type == "RIFF":
                is_mismatch = False  # WEBP uses RIFF container
            else:
                is_mismatch = detected_type != extension_type
        
        # Increase danger if mismatch detected
        if is_mismatch:
            danger_level = min(5, danger_level + 2)
        
        result = {
            "filepath": filepath,
            "extension": extension_type,
            "detected_type": detected_type or "UNKNOWN",
            "description": description,
            "danger_level": danger_level,
            "danger_stars": self.signatures.DANGER_LEVELS.get(danger_level, "Unknown"),
            "risk_description": self.signatures.RISK_DESCRIPTIONS.get(danger_level, "Unknown risk level"),
            "is_mismatch": is_mismatch,
            "magic_bytes": magic_bytes[:8].hex().upper(),
            "file_size": os.path.getsize(filepath)
        }
        
        if include_entropy:
            result["entropy"] = self.calculate_entropy(magic_bytes)
        
        if include_hash:
            result["sha256"] = self.hash_file(filepath)
        
        return result
    
    def print_analysis(self, result: Dict):
        """Print formatted analysis results"""
        if "error" in result:
            print(f"❌ Error: {result['error']}")
            return
        
        print(f"\n🔍 File Analysis: {os.path.basename(result['filepath'])}")
        print(f"📁 Path: {result['filepath']}")
        print(f"📏 Size: {result['file_size']:,} bytes")
        print(f"🏷️  Extension: {result['extension']}")
        print(f"🔬 Detected Type: {result['detected_type']}")
        print(f"📝 Description: {result['description']}")
        print(f"🧬 Magic Bytes: {result['magic_bytes']}")
        
        if result['is_mismatch']:
            print(f"\n⚠️  MISMATCH DETECTED!")
            print(f"🚨 Extension says: {result['extension']}")
            print(f"🔍 Actually is: {result['detected_type']}")
        
        print(f"\n🔥 Danger Level: {result['danger_stars']}")
        print(f"💡 Risk Info: {result['risk_description']}")
        
        if result['is_mismatch']:
            print(f"\n🛡️  Security Alert: Possible file spoofing detected!")
            print(f"   This could indicate malware disguising itself.")
    
    def scan_directory(self, directory: str, **kwargs):
        """Scan all files in directory"""
        results = []
        
        for root, dirs, files in os.walk(directory):
            for file in files:
                filepath = os.path.join(root, file)
                result = self.analyze_file(filepath, **kwargs)
                if "error" not in result:
                    results.append(result)
        
        return results
    
    def quarantine_file(self, filepath: str, quarantine_dir: str):
        """Move suspicious file to quarantine directory"""
        try:
            os.makedirs(quarantine_dir, exist_ok=True)
            dest = os.path.join(quarantine_dir, os.path.basename(filepath))
            os.rename(filepath, dest)
            return dest
        except Exception as e:
            return None

def main():
    parser = argparse.ArgumentParser(description='🧠 Revealt - File Type Verification Tool')
    parser.add_argument('file', nargs='?', help='File to analyze')
    parser.add_argument('-s', '--scan', help='Scan directory')
    parser.add_argument('-d', '--deep', action='store_true', help='Deep scan (4KB vs 16 bytes)')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('-H', '--hash', action='store_true', help='Include SHA256 hash')
    parser.add_argument('-e', '--entropy', action='store_true', help='Calculate entropy')
    parser.add_argument('-m', '--mismatch', action='store_true', help='Show only mismatches')
    parser.add_argument('-r', '--risk', action='store_true', help='Show only high risk (3+)')
    parser.add_argument('-j', '--json', action='store_true', help='JSON output')
    parser.add_argument('-q', '--quarantine', help='Quarantine directory for suspicious files')
    
    args = parser.parse_args()
    revealt = Revealt()
    results = []
    
    def process_file(filepath):
        result = revealt.analyze_file(
            filepath, 
            deep=args.deep,
            include_hash=args.hash,
            include_entropy=args.entropy
        )
        
        if "error" in result:
            return
        
        # Apply filters
        if args.mismatch and not result['is_mismatch']:
            return
        if args.risk and result['danger_level'] < 3:
            return
        
        # Quarantine if needed
        if args.quarantine and result['danger_level'] >= 4:
            quarantined = revealt.quarantine_file(filepath, args.quarantine)
            if quarantined:
                result['quarantined'] = quarantined
        
        results.append(result)
        
        if not args.json:
            revealt.print_analysis(result)
    
    if args.scan:
        for root, dirs, files in os.walk(args.scan):
            for file in files:
                process_file(os.path.join(root, file))
    elif args.file:
        process_file(args.file)
    else:
        parser.print_help()
        return
    
    if args.json:
        print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()