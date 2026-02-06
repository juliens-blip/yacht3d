Param(
  [string]$ProjectRoot = "C:\Users\beatr\yacht3d"
)

Write-Host "Running frontend lint/build..."
Push-Location (Join-Path $ProjectRoot "frontend")
try {
  npm run lint
  if ($LASTEXITCODE -ne 0) { throw "lint failed" }
  npm run build
  if ($LASTEXITCODE -ne 0) { throw "build failed" }
} finally {
  Pop-Location
}

Write-Host "Running backend pytest..."
$venvPython = Join-Path $ProjectRoot ".venv-win\Scripts\python.exe"
if (-Not (Test-Path $venvPython)) {
  throw "Python venv not found at $venvPython"
}

& $venvPython -m pytest (Join-Path $ProjectRoot "backend\tests")
if ($LASTEXITCODE -ne 0) { throw "pytest failed" }

Write-Host "All tests passed."
