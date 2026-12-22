$kok = Split-Path -Parent $PSScriptRoot
$python = "C:\Users\Akrep\AppData\Local\Programs\Python\Python314\python.exe"
if (-not (Test-Path $python)) { $python = "python" }
$adres = "http://127.0.0.1:5050"
$veri = "$kok\05_Uygulama\veri.json"

function Test-Site {
    try { $c = Invoke-RestMethod "$adres/saglik" -TimeoutSec 2; return ($c.kip -eq "normal") } catch { return $false }
}

if (-not (Test-Path "$kok\05_Uygulama\ornek_hesaplar.json")) {
    & $python "$kok\araclar\hesap_yonet.py" ornek | Out-Null
}

if (-not (Test-Site)) {
    $ilkKez = -not (Test-Path $veri)
    Start-Process -FilePath $python -ArgumentList "`"$kok\05_Uygulama\calistir.py`" --port 5050" -WorkingDirectory $kok -WindowStyle Minimized
    for ($i = 0; $i -lt 40 -and -not (Test-Site); $i++) { Start-Sleep -Milliseconds 500 }
    if ($ilkKez) { & $python "$kok\araclar\ornek_veri_yukle.py" $adres | Out-Null }
}

Start-Process $adres
