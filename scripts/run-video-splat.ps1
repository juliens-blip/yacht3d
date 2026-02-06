Param(
  [string]$ProjectRoot = "C:\Users\beatr\yacht3d",
  [string]$VideoPath = "C:\Users\beatr\Downloads\Miss Candy BF.mov",
  [int]$Every = 10
)

$venvPython = Join-Path $ProjectRoot ".venv-win\Scripts\python.exe"
if (-Not (Test-Path $venvPython)) {
  throw "Python venv not found at $venvPython"
}

# Ensure ffmpeg is available to nerfstudio
$ffmpegCmd = Get-Command ffmpeg -ErrorAction SilentlyContinue
if ($ffmpegCmd) {
  $ffmpegPath = $ffmpegCmd.Source
} else {
  $ffmpegPath = "C:\Program Files\ffmpeg\bin\ffmpeg.exe"
  if (-Not (Test-Path $ffmpegPath)) {
    $ffmpegPath = $null
  }
}

if ($ffmpegPath) {
  $ffmpegDir = Split-Path $ffmpegPath -Parent
  if ($env:Path -notlike "*$ffmpegDir*") {
    $env:Path = "$env:Path;$ffmpegDir"
  }
  $env:FFMPEG_PATH = $ffmpegPath
  $ffprobePath = Join-Path $ffmpegDir "ffprobe.exe"
  if (Test-Path $ffprobePath) {
    $env:FFPROBE_PATH = $ffprobePath
  }
}

$framesDir = Join-Path $ProjectRoot "backend\storage\splat_frames\video"
$extractScript = Join-Path $ProjectRoot "backend\tests\extract_frames.py"

Write-Host "Extracting frames from $VideoPath ..."
& $venvPython $extractScript $VideoPath $framesDir --every $Every
if ($LASTEXITCODE -ne 0) { throw "Frame extraction failed" }

$nsProcess = Join-Path $ProjectRoot ".venv-win\Scripts\ns-process-data.exe"
$nsTrain = Join-Path $ProjectRoot ".venv-win\Scripts\ns-train.exe"
if (Test-Path $nsTrain) {
  Write-Host "nerfstudio detected."
  if (Test-Path $nsProcess) {
    $nerfOut = Join-Path $ProjectRoot "backend\storage\nerfstudio"
    Write-Host "Processing video into nerfstudio dataset..."
    & $nsProcess "video" "--data" $VideoPath "--output-dir" $nerfOut
    if ($LASTEXITCODE -ne 0) { throw "ns-process-data failed" }
    Write-Host "Now you can train:"
    Write-Host "  $nsTrain splatfacto --data $nerfOut"
  } else {
    Write-Host "ns-process-data not found, but ns-train exists. Run:"
    Write-Host "  ns-process-data video --data $VideoPath --output-dir $ProjectRoot\\backend\\storage\\nerfstudio"
    Write-Host "  ns-train splatfacto --data $ProjectRoot\\backend\\storage\\nerfstudio"
  }
} else {
  Write-Host "nerfstudio not installed. To install (requires build tools):"
  Write-Host "  C:\Users\beatr\yacht3d\.venv-win\Scripts\python.exe -m pip install nerfstudio"
  Write-Host "If install fails with fpsample, install Visual Studio Build Tools (C++)."
}
