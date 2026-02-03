Param(
  [string]$ProjectRoot = "C:\Users\beatr\yacht3d",
  [string]$BlenderPath = "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe",
  [string]$GeminiKey = ""
)

$envFile = Join-Path $ProjectRoot "backend\.env"
$envExample = Join-Path $ProjectRoot "backend\.env.example"

if (-Not (Test-Path $envFile)) {
  Copy-Item $envExample $envFile
}

Write-Host "Checking Blender..."
$blenderFound = $false
try {
  $blenderVersion = & $BlenderPath --version 2>$null
  if ($LASTEXITCODE -eq 0) {
    $blenderFound = $true
    Write-Host "Blender OK:" $BlenderPath
  }
} catch {}

if (-Not $blenderFound) {
  Write-Host "Blender not found at $BlenderPath"
  Write-Host "Install via: winget install BlenderFoundation.Blender"
  Write-Host "Then re-run this script with -BlenderPath set to blender.exe"
}

# Update .env entries
(Get-Content $envFile) | Where-Object {$_ -notmatch "^BLENDER_PATH=" -and $_ -notmatch "^GEMINI_API_KEY="} | Set-Content $envFile
Add-Content $envFile "BLENDER_PATH=$BlenderPath"
if ($GeminiKey -ne "") {
  Add-Content $envFile "GEMINI_API_KEY=$GeminiKey"
}

Write-Host "Updated .env at $envFile"
Write-Host "To verify:"
Write-Host "  cd $ProjectRoot\backend"
Write-Host "  ..\.venv-win\Scripts\python.exe -c \"from services.blender_pipeline import find_blender_executable; print(find_blender_executable())\""
