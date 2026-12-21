# Word/PowerPoint ile: rapordaki İçindekiler alanını günceller, raporu ve sunumu PDF'e çevirir.
# Kullanım (proje kökünden):  powershell -ExecutionPolicy Bypass -File araclar\pdf_yap.ps1
$ErrorActionPreference = "Stop"
$kok = Split-Path -Parent $PSScriptRoot
$docx = Join-Path $kok "08_Rapor_ve_Tablolar\BMH405_Ara_Teslim_Raporu.docx"
if (Test-Path $docx) {
    $w = New-Object -ComObject Word.Application
    $w.Visible = $false
    try {
        $d = $w.Documents.Open($docx)
        foreach ($t in $d.TablesOfContents) { $t.Update() }
        $d.Fields.Update() | Out-Null
        $d.Save()
        $d.ExportAsFixedFormat(($docx -replace '\.docx$', '.pdf'), 17)   # 17 = PDF
        $d.Close()
        "PDF: rapor"
    } finally { $w.Quit() }
}
$pptx = Join-Path $kok "09_Sunum\BMH405_Ara_Teslim_Sunumu.pptx"
if (Test-Path $pptx) {
    $p = New-Object -ComObject PowerPoint.Application
    try {
        $s = $p.Presentations.Open($pptx, $true, $false, $false)
        $s.SaveAs(($pptx -replace '\.pptx$', '.pdf'), 32)                # 32 = PDF
        $s.Close()
        "PDF: sunum"
    } finally { $p.Quit() }
}
