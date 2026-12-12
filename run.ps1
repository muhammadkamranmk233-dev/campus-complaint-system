Set-Location $PSScriptRoot
$secure = Read-Host "Enter campus_app password" -AsSecureString
$env:DB_PASSWORD = [System.Net.NetworkCredential]::new("", $secure).Password
.\venv\Scripts\python.exe app.py