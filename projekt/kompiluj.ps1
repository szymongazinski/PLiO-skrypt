param([switch]$Otworz)
$ErrorActionPreference = 'Stop'
$buildDir = Join-Path $PSScriptRoot 'build'
$latexDir = Join-Path $PSScriptRoot 'latex'
$courseDir = Split-Path -Parent $PSScriptRoot
$latestPdf = Join-Path $courseDir 'PLiO.pdf'
New-Item -ItemType Directory -Path $buildDir -Force | Out-Null
Push-Location $latexDir
try {
    1..3 | ForEach-Object {
        & pdflatex -interaction=nonstopmode -halt-on-error -file-line-error "-output-directory=$buildDir" main.tex
        if ($LASTEXITCODE -ne 0) {
            throw 'Kompilacja nie powiodla sie. Poprzedni PDF zostaje zachowany.'
        }
    }
    $logPath = Join-Path $buildDir 'main.log'
    $mainLog = Get-Content -LiteralPath $logPath -Raw
    if ($mainLog -match 'undefined references|multiply defined|Rerun to get cross-references right|Label\(s\) may have changed|Overfull \\[hv]box|destination with the same identifier|Missing character') {
        throw "Sprawdz sklad, czcionki i odsylacze w $logPath."
    }
} finally { Pop-Location }

Move-Item -LiteralPath (Join-Path $buildDir 'main.pdf') -Destination $latestPdf -Force
Write-Host "Najnowszy PDF: $latestPdf"
if ($Otworz) { Invoke-Item -LiteralPath $latestPdf }
