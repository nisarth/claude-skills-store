# Show which tools are installed and which skills they unlock. Installs nothing.
# Usage: .\scripts\daily\check-tools.ps1
$store = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$catalog = Get-Content (Join-Path $store "skills-catalog.json") -Raw -Encoding utf8 | ConvertFrom-Json

function Test-Cmd($name) { [bool](Get-Command $name -ErrorAction SilentlyContinue) }
function Test-PyMod($mod) {
    if (-not (Test-Cmd "python")) { return $false }
    $null = & python -c "import $mod" 2>$null
    return ($LASTEXITCODE -eq 0)
}

$checks = @(
    @{ Need = "Python"; Ok = (Test-Cmd "python"); Install = "winget install Python.Python.3.12" },
    @{ Need = "python-docx / openpyxl / python-pptx"; Ok = ((Test-PyMod "docx") -and (Test-PyMod "openpyxl") -and (Test-PyMod "pptx")); Install = "pip install python-docx openpyxl python-pptx lxml Pillow" },
    @{ Need = "Node.js/npx"; Ok = (Test-Cmd "npx"); Install = "winget install OpenJS.NodeJS.LTS" },
    @{ Need = "ffmpeg"; Ok = (Test-Cmd "ffmpeg"); Install = "winget install Gyan.FFmpeg" },
    @{ Need = "LibreOffice"; Ok = ((Test-Cmd "soffice") -or (Test-Path "C:\Program Files\LibreOffice\program\soffice.exe")); Install = "winget install TheDocumentFoundation.LibreOffice" },
    @{ Need = "Docker"; Ok = (Test-Cmd "docker"); Install = "winget install Docker.DockerDesktop" },
    @{ Need = "WP-CLI"; Ok = (Test-Cmd "wp"); Install = "see https://wp-cli.org (needs PHP), or use wp-env via Docker" },
    @{ Need = "Playwright"; Ok = (Test-Cmd "playwright"); Install = "npx playwright install" },
    @{ Need = "Git"; Ok = (Test-Cmd "git"); Install = "winget install Git.Git" }
)

"{0,-38} {1,-9} {2,7}  {3}" -f "Tool", "Status", "Skills", "Install (run only if you want it)"
"-" * 110
foreach ($c in $checks) {
    $key = ($c.Need -split " ")[0]
    if ($c.Need -like "python-docx*") { $key = "office" }
    $count = switch ($key) {
        "office" { ($catalog.skills | Where-Object { $_.category -eq "office-documents" }).Count }
        default  { ($catalog.skills | Where-Object { $_.requires -and ($_.requires -join ";") -match [regex]::Escape($key) }).Count }
    }
    $status = if ($c.Ok) { "OK" } else { "missing" }
    $color = if ($c.Ok) { "Green" } else { "Yellow" }
    Write-Host ("{0,-38} {1,-9} {2,7}  {3}" -f $c.Need, $status, $count, $(if ($c.Ok) { "" } else { $c.Install })) -ForegroundColor $color
}
""
"API keys are never stored in files. Set them as environment variables when a skill needs one, for example:"
'  [Environment]::SetEnvironmentVariable("GEMINI_API_KEY", "<your key>", "User")'
exit 0
