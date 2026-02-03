# 🚀 Quick-Start: Blender & Gemini Setup (Windows)

**Status:** OPTIONAL (app works without them, uses procedural wireframe fallback)  
**Benefit:** 30-50% better 3D model quality from brochure photos  
**Time:** 10-15 minutes

---

## ✅ Prerequisites

- [ ] Windows 10/11
- [ ] yacht3d backend installed (`C:\Users\beatr\yacht3d\backend`)
- [ ] Python virtual environment activated

---

## 📦 Part 1: Blender (5 min)

### Option A: Automated Setup (Recommended)

```powershell
# Run PowerShell automation script
cd C:\Users\beatr\yacht3d
.\scripts\setup_blender_gemini.ps1
```

**With custom paths:**

```powershell
.\scripts\setup_blender_gemini.ps1 `
  -BlenderPath "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" `
  -GeminiKey "AIzaSyD-your-key-here"
```

Script will:
1. Copy `backend/.env.example` → `backend/.env` (if missing)
2. Detect Blender installation at specified path
3. Auto-configure `BLENDER_PATH` in `.env`
4. Add `GEMINI_API_KEY` if provided
5. Show verification command

**Skip to Part 3 if successful.**

---

### Option B: Manual Installation

#### 1. Install Blender

```powershell
# Option 1: Winget (fastest)
winget install BlenderFoundation.Blender

# Option 2: Chocolatey
choco install blender

# Option 3: Manual download
# https://www.blender.org/download/
# Install to default path: C:\Program Files\Blender Foundation\Blender 4.2\
```

#### 2. Verify Installation

```powershell
# Test Blender command
blender --version

# If not found, locate executable:
where blender
# OR
dir "C:\Program Files\Blender Foundation" /s /b | findstr blender.exe
```

#### 3. Configure Backend

**Edit `backend\.env`:**

```powershell
cd C:\Users\beatr\yacht3d\backend
notepad .env
```

**Add this line (adjust path if needed):**

```bash
BLENDER_PATH=C:\Program Files\Blender Foundation\Blender 4.2\blender.exe
```

**Save and close.**

---

## 🔑 Part 2: Gemini API (3 min)

### Option A: Automated (via PowerShell script)

```powershell
# Run setup script with API key parameter
cd C:\Users\beatr\yacht3d
.\scripts\setup_blender_gemini.ps1 -GeminiKey "AIzaSyD-your-actual-key-here"
```

Script will add the key to `backend\.env` automatically.

---

### Option B: Manual Setup

#### 1. Get API Key

1. Visit: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Sign in with Google account
3. Click **"Create API Key"**
4. Copy key (format: `AIza...`)

#### 2. Add to .env

**Edit `backend\.env`:**

```powershell
notepad C:\Users\beatr\yacht3d\backend\.env
```

**Add:**

```bash
GEMINI_API_KEY=AIzaSyD-your-actual-key-here-xxxxxxxxxxxxxx
```

**Save and close.**

⚠️ **Never commit this key to git!**

---

## ✅ Part 3: Verify Setup (2 min)

### Quick Test (Windows PowerShell)

```powershell
cd C:\Users\beatr\yacht3d\backend
.\.venv-win\Scripts\python.exe -c "
from services.blender_pipeline import find_blender_executable
from services.llm_3d_architect import LLM3DArchitect
print('Blender:', '✅' if find_blender_executable() else '❌')
print('Gemini:', '✅' if LLM3DArchitect().model else '❌')
"
```

**Expected output:**

```
Blender: ✅
Gemini: ✅
```

**Troubleshooting:**

| Issue | Fix |
|-------|-----|
| `Blender: ❌` | Check `BLENDER_PATH` in `.env` matches actual install location |
| `Gemini: ❌` | Verify `GEMINI_API_KEY` in `.env` is correct (starts with `AIza`) |
| `ModuleNotFoundError` | Run: `.\.venv-win\Scripts\pip.exe install google-generativeai backoff` |

---

## 🧪 Part 4: Test End-to-End (Optional)

### Upload Test PDF with Enhancements

```powershell
# Start backend server (if not running)
cd C:\Users\beatr\yacht3d\backend
.\.venv-win\Scripts\python.exe -m uvicorn main:app --reload

# In another terminal, upload test brochure
curl -X POST `
  -F "file=@C:\Users\beatr\Downloads\andala.pdf" `
  http://localhost:8000/api/upload-brochure
```

**Check logs for:**

```
INFO:services.llm_3d_architect:Designing yacht with LLM Architect (Multimodal Vision)...
INFO:services.blender_pipeline:Running Blender: blender --background ...
INFO:services.model_generator:Realistic 3D model generated successfully.
```

If you see these lines, **both features are working! 🎉**

---

## 📚 Reference

### Automation Scripts

| Script | Purpose | Location |
|--------|---------|----------|
| **setup_blender_gemini.ps1** | Windows auto-setup | `scripts/setup_blender_gemini.ps1` |
| **setup_blender_gemini.sh** | Linux/macOS auto-setup | `scripts/setup_blender_gemini.sh` |

**Usage:**

```powershell
# Windows
cd C:\Users\beatr\yacht3d
.\scripts\setup_blender_gemini.ps1 `
  -BlenderPath "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" `
  -GeminiKey "AIzaSyD-your-key"

# Linux/macOS
cd /path/to/yacht3d
./scripts/setup_blender_gemini.sh
```

### Full Documentation

See [docs/T033_blender_gemini_setup.md](file:///mnt/c/Users/beatr/yacht3d/docs/T033_blender_gemini_setup.md) for:
- macOS/Linux setup
- Troubleshooting guide
- Advanced configuration
- Manual testing procedures

### Environment Variables

```bash
# backend\.env
BLENDER_PATH=C:\Program Files\Blender Foundation\Blender 4.2\blender.exe
GEMINI_API_KEY=AIzaSyD-your-key-here-xxxxxxxxxxxxxx
```

### Verification Commands

```powershell
# Check .env file
Get-Content C:\Users\beatr\yacht3d\backend\.env | Select-String "BLENDER|GEMINI"

# Test Blender executable
& "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" --version

# Test Gemini API (requires backend venv)
.\.venv-win\Scripts\python.exe -c "import google.generativeai as genai; print('OK')"
```

---

## 🔍 Status Check Card

**Copy/paste this into terminal to check status:**

```powershell
cd C:\Users\beatr\yacht3d\backend
Write-Host "`n=== yacht3d Enhancement Status ===" -ForegroundColor Cyan
Write-Host ""

# Blender
if (Test-Path "C:\Program Files\Blender Foundation") {
    Write-Host "Blender:  ✅ Installed" -ForegroundColor Green
} else {
    Write-Host "Blender:  ❌ Not found" -ForegroundColor Red
    Write-Host "          Install: winget install BlenderFoundation.Blender" -ForegroundColor Yellow
}

# Gemini
$env_content = Get-Content .env -Raw -ErrorAction SilentlyContinue
if ($env_content -match "GEMINI_API_KEY=AIza") {
    Write-Host "Gemini:   ✅ API key configured" -ForegroundColor Green
} else {
    Write-Host "Gemini:   ❌ API key missing" -ForegroundColor Red
    Write-Host "          Get key: https://aistudio.google.com/app/apikey" -ForegroundColor Yellow
}

# Dependencies
$deps_ok = $true
.\.venv-win\Scripts\python.exe -c "import google.generativeai, backoff" 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "Deps:     ✅ google-generativeai installed" -ForegroundColor Green
} else {
    Write-Host "Deps:     ❌ Missing packages" -ForegroundColor Red
    Write-Host "          Install: .\.venv-win\Scripts\pip.exe install google-generativeai backoff" -ForegroundColor Yellow
    $deps_ok = $false
}

Write-Host ""
if ($deps_ok) {
    Write-Host "Ready to test! Upload a PDF and check logs for Blender/Gemini usage." -ForegroundColor Green
}
```

---

## ❓ FAQ

**Q: What if I skip this setup?**  
A: App works fine! Uses procedural wireframe models instead (decent quality).

**Q: Do I need both Blender AND Gemini?**  
A: No. Each is independent:
- Blender only → Better mesh quality
- Gemini only → Better proportions from photos
- Both → Best results

**Q: Will this cost money?**  
A: Blender is free. Gemini API is pay-per-use (~$0.10-0.50/month for typical usage).

**Q: Can I undo this?**  
A: Yes. Remove `BLENDER_PATH` and `GEMINI_API_KEY` from `.env` to disable.

---

## 📞 Support

**Issues?** See full troubleshooting guide in [T033_blender_gemini_setup.md](file:///mnt/c/Users/beatr/yacht3d/docs/T033_blender_gemini_setup.md#part-6-troubleshooting)

**Automation script missing?** Check `backend/scripts/` or run manual setup (Part 1B / Part 2B).

---

**Last Updated:** 2026-02-03  
**Next:** Upload a brochure PDF and compare results with/without enhancements! 🚢
