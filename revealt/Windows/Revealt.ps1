# Revealt PowerShell Launcher
Write-Host "🧠 Revealt - File Type Analyzer" -ForegroundColor Cyan
Write-Host "Starting GUI..." -ForegroundColor Green

try {
    python revealt_gui.py
} catch {
    Write-Host ""
    Write-Host "❌ Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.7+ from python.org" -ForegroundColor Yellow
    Write-Host "Then run this script again." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
}
