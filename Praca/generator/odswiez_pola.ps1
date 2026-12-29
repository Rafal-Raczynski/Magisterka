# Odswieza pola (SEQ, odwolania, spis tresci, spisy rysunkow i tabel) w pracy otwierajac ja w Wordzie
# w tle, a nastepnie zapisuje plik. Uruchomienie:
#   powershell -File Praca\generator\odswiez_pola.ps1 -Sciezka "C:\...\praca_..._rozdz1-4.docx" [-Pdf "C:\temp\praca.pdf"]
param(
    [Parameter(Mandatory = $true)][string]$Sciezka,
    [string]$Pdf = ""
)
$ErrorActionPreference = "Stop"
$m = [Type]::Missing
try { $w = [Runtime.InteropServices.Marshal]::GetActiveObject("Word.Application") }
catch { $w = New-Object -ComObject Word.Application }
$aktywny = $null
try { $aktywny = $w.ActiveDocument } catch { }

# Documents.Open: FileName, ConfirmConversions, ReadOnly, AddToRecentFiles, ..., Visible (12. parametr)
$doc = $w.Documents.Open($Sciezka, $false, $false, $false, $m, $m, $m, $m, $m, $m, $m, $false)
try {
    foreach ($typ in 12, 10, 3) {          # SEQ, STYLEREF, REF
        foreach ($f in $doc.Fields) { if ($f.Type -eq $typ) { [void]$f.Update() } }
    }
    for ($i = 0; $i -lt 2; $i++) {         # dwa przebiegi, bo dlugosc spisow wplywa na numery stron
        foreach ($t in $doc.TablesOfFigures) { [void]$t.Update() }
        foreach ($t in $doc.TablesOfContents) { [void]$t.Update() }
    }
    "Stron: " + $doc.ComputeStatistics(2)
    "Spisow rysunkow/tabel: " + $doc.TablesOfFigures.Count + ", spisow tresci: " + $doc.TablesOfContents.Count
    if ($Pdf -ne "") { $doc.ExportAsFixedFormat($Pdf, 17) }
    $doc.Save()
}
finally {
    $doc.Close(0)
    if ($aktywny -ne $null) { try { $aktywny.Activate() } catch { } }
}
