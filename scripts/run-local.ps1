Param(
  [string]$ProjectRoot = "C:\Users\beatr\yacht3d"
)

$backend = Join-Path $ProjectRoot "backend"
$frontend = Join-Path $ProjectRoot "frontend"
$venvPython = Join-Path $ProjectRoot ".venv-win\Scripts\python.exe"

if (-Not (Test-Path $venvPython)) {
  throw "Python venv not found at $venvPython"
}

Write-Host "Starting backend..."
Start-Process -WorkingDirectory $backend -FilePath $venvPython -ArgumentList "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"

Write-Host "Starting frontend..."
Start-Process -WorkingDirectory $frontend -FilePath "npm" -ArgumentList "run", "dev"

Write-Host "Backend: http://localhost:8000"
Write-Host "Frontend: http://localhost:5173"
