#!/usr/bin/env python3
"""
Test script for Revealt - demonstrates file spoofing detection
"""

import os
import tempfile
from revealt import Revealt

def create_test_files():
    """Create test files with mismatched extensions"""
    test_dir = tempfile.mkdtemp(prefix="revealt_test_")
    
    # Create a fake PDF (actually JPEG)
    jpeg_magic = b'\xFF\xD8\xFF\xE0\x00\x10JFIF\x00\x01'
    with open(f"{test_dir}/invoice.pdf", "wb") as f:
        f.write(jpeg_magic + b"fake jpeg data" * 100)
    
    # Create a fake image (actually executable)
    exe_magic = b'\x4D\x5A\x90\x00\x03\x00\x00\x00'
    with open(f"{test_dir}/photo.jpg", "wb") as f:
        f.write(exe_magic + b"fake exe data" * 100)
    
    # Create legitimate PNG
    png_magic = b'\x89\x50\x4E\x47\x0D\x0A\x1A\x0A'
    with open(f"{test_dir}/image.png", "wb") as f:
        f.write(png_magic + b"fake png data" * 100)
    
    return test_dir

def run_tests():
    """Run Revealt tests"""
    print("🧪 Creating test files...")
    test_dir = create_test_files()
    
    revealt = Revealt()
    
    print(f"\n🔍 Testing Revealt on: {test_dir}")
    
    # Test individual files
    test_files = [
        "invoice.pdf",  # JPEG disguised as PDF
        "photo.jpg",    # EXE disguised as JPEG  
        "image.png"     # Legitimate PNG
    ]
    
    for filename in test_files:
        filepath = os.path.join(test_dir, filename)
        result = revealt.analyze_file(filepath)
        revealt.print_analysis(result)
        print("-" * 60)
    
    # Test directory scan
    print("\n📂 Directory scan results:")
    revealt.scan_directory(test_dir)
    
    print(f"\n🧹 Test files created in: {test_dir}")
    print("   (You can manually delete this directory when done)")

if __name__ == "__main__":
    run_tests()