param(
    [string]$Case = "case1-ldo",
    [ValidateSet("design", "review")][string]$Mode = "design",
    [ValidateSet("on", "off")][string]$Knowledge = "on",
    [int]$K = 8
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$repo = Split-Path $PSScriptRoot -Parent
$python = (Get-Command python -ErrorAction SilentlyContinue | Select-Object -First 1).Source
if (-not $python) {
    $python = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\python.exe"
}
if (-not (Test-Path $python)) {
    throw "找不到 python，请安装 Python 3.10+ 或加入 PATH"
}

$out = Join-Path $repo "cases\$Case\prompt.$Mode.md"
Push-Location $repo
try {
    & $python -m agent prompt --case $Case --mode $Mode --knowledge $Knowledge --k $K --out $out
    Write-Host "完成：$out"
}
finally {
    Pop-Location
}
