# Find (and optionally fix) em dashes in text files. Default: report only.
# Usage: .\scripts\daily\check-em-dash.ps1 -Path D:\projects\acme-site\deliverables [-Fix]
param([string]$Path = ".", [switch]$Fix)
$em = [char]0x2014
$ext = ".md", ".txt", ".html", ".htm", ".css", ".js", ".ts", ".tsx", ".jsx", ".php", ".py", ".json", ".csv", ".yml", ".yaml"
$hits = 0
Get-ChildItem -Path $Path -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $ext -contains $_.Extension.ToLower() -and $_.FullName -notmatch "\\(\.git|node_modules|_archive)\\" } |
    ForEach-Object {
        $text = Get-Content $_.FullName -Raw -Encoding utf8 -ErrorAction SilentlyContinue
        if ($text -and $text.Contains($em)) {
            $n = ([regex]::Matches($text, [regex]::Escape($em))).Count
            $hits += $n
            if ($Fix) {
                $text = $text.Replace(" $em ", " - ").Replace("$em", " - ")
                Set-Content -Path $_.FullName -Value $text -Encoding utf8 -NoNewline
                Write-Host "fixed $n in $($_.FullName)" -ForegroundColor Green
            } else {
                Write-Host "$n in $($_.FullName)" -ForegroundColor Yellow
            }
        }
    }
if ($hits -eq 0) { Write-Host "No em dashes found." -ForegroundColor Green }
elseif (-not $Fix) { Write-Host "$hits em dashes found. Re-run with -Fix to replace them with ' - '." }
# Office files (.docx/.pptx/.xlsx) are not scanned; ask Claude to check those with the office-files-playbook.
