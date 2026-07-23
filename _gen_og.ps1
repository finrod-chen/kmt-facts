#requires -Version 5.1
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Drawing.Text

$W    = 1200
$H    = 630
$padX = 72

$paper    = [System.Drawing.Color]::FromArgb(237,238,233)
$card     = [System.Drawing.Color]::FromArgb(251,251,248)
$ink      = [System.Drawing.Color]::FromArgb(28,31,27)
$muted    = [System.Drawing.Color]::FromArgb(107,111,104)
$rule     = [System.Drawing.Color]::FromArgb(215,217,209)
$conv     = [System.Drawing.Color]::FromArgb(163,44,36)
$trial    = [System.Drawing.Color]::FromArgb(154,107,0)
$noconv   = [System.Drawing.Color]::FromArgb(0,21,154)
$alleged  = [System.Drawing.Color]::FromArgb(86,99,114)
$FSB      = [System.Drawing.FontStyle]::Bold
$FSR      = [System.Drawing.FontStyle]::Regular

$bmp = New-Object -TypeName System.Drawing.Bitmap -ArgumentList @($W, $H)
$gfx = [System.Drawing.Graphics]::FromImage($bmp)
$gfx.SmoothingMode     = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$gfx.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$gfx.PixelOffsetMode   = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$gfx.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$gfx.Clear($paper)

$hairPen = New-Object -TypeName System.Drawing.Pen -ArgumentList @([System.Drawing.Color]::FromArgb(40,191,194,184), 1)
$gfx.DrawLine($hairPen, $padX, 100, ($W - $padX), 100)

$eyebrowFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Consolas', 16, $FSB)
$eyebrowBrush = New-Object -TypeName System.Drawing.SolidBrush -ArgumentList @($muted)
$sfLeft       = New-Object -TypeName System.Drawing.StringFormat
$gfx.DrawString('PUBLIC ACCOUNTABILITY LEDGER   ·   FACT-CHECK ARCHIVE   ·   2026', $eyebrowFont, $eyebrowBrush, ($padX + 4), 44, $sfLeft)

$rulePen = New-Object -TypeName System.Drawing.Pen -ArgumentList @($conv, 4)
$gfx.DrawLine($rulePen, $padX, 110, ($W - $padX), 110)

$t = ''
$t += [char]0x4E2D
$t += [char]0x570B
$t += [char]0x570B
$t += [char]0x6C11
$t += [char]0x9EE8
$t += [char]0x5F0A
$t += [char]0x6848
$t += [char]0x7D00
$t += [char]0x9304

$titleFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Noto Serif TC', 104, $FSB)
$titleBrush = New-Object -TypeName System.Drawing.SolidBrush -ArgumentList @($ink)
$gfx.DrawString($t, $titleFont, $titleBrush, ($padX - 4), 142, $sfLeft)

$s = [char]0x2014 + ' '
$s += [char]0x4E8B
$s += [char]0x5BE6
$s += [char]0x67E5
$s += [char]0x6838
$s += [char]0x6A94
$s += [char]0x6848
$subFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Noto Serif TC', 50, $FSR)
$subBrush = New-Object -TypeName System.Drawing.SolidBrush -ArgumentList @($muted)
$gfx.DrawString($s, $subFont, $subBrush, ($padX - 4), 286, $sfLeft)

$descFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Noto Sans TC', 24, $FSR)
$descBrush = New-Object -TypeName System.Drawing.SolidBrush -ArgumentList @([System.Drawing.Color]::FromArgb(51,55,47))
$gfx.DrawString('以 PTT 論壇「中國國民黨貪腐一覽表」為底本，逐案比對判決、新聞報導與公開資料。', $descFont, $descBrush, ($padX - 2), 372, $sfLeft)

$chipsY        = 470
$chipW         = 244
$chipH         = 76
$chipGap       = 16
$chipBorderPen = New-Object -TypeName System.Drawing.Pen -ArgumentList @($rule, 1)
$cardBrush     = New-Object -TypeName System.Drawing.SolidBrush -ArgumentList @($card)
$chipNameFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Noto Sans TC', 22, $FSB)
$chipLblFont   = New-Object -TypeName System.Drawing.Font -ArgumentList @('Consolas', 10, $FSR)
$chipLblBrush  = New-Object System.Drawing.SolidBrush $muted
$chipNameBrush = New-Object System.Drawing.SolidBrush $ink

$cn1 = [char]0x5DF2 + [char]0x5B9A + [char]0x7F6A
$cn2 = [char]0x5BE9 + [char]0x7406 + [char]0x4E2D
$cn3 = [char]0x7121 + [char]0x7F6A + [char]0x5B9A + [char]0x8B7D
$cn4 = [char]0x5F85 + [char]0x67E5 + [char]0x8B49

$chip1 = New-Object -TypeName psobject -Property @{ name=$cn1; color=$conv;    label='CONVICTED' }
$chip2 = New-Object -TypeName psobject -Property @{ name=$cn2; color=$trial;   label='ON TRIAL'  }
$chip3 = New-Object -TypeName psobject -Property @{ name=$cn3; color=$noconv;  label='ACQUITTED' }
$chip4 = New-Object -TypeName psobject -Property @{ name=$cn4; color=$alleged; label='PENDING'   }
$chips = @($chip1, $chip2, $chip3, $chip4)

$xC = $padX
foreach ($chip in $chips) {
  $gfx.FillRectangle($cardBrush, $xC, $chipsY, $chipW, $chipH)
  $gfx.DrawRectangle($chipBorderPen, $xC, $chipsY, $chipW, $chipH)
  $dotBrush = New-Object System.Drawing.SolidBrush $chip.color
  $dotPen   = New-Object System.Drawing.Pen $chip.color, 1
  $gfx.FillEllipse($dotBrush, ($xC + 18), ($chipsY + 28), 16, 16)
  $gfx.DrawEllipse($dotPen, ($xC + 18), ($chipsY + 28), 16, 16)
  $gfx.DrawString($chip.name,  $chipNameFont, $chipNameBrush, ($xC + 46), ($chipsY + 14), $sfLeft)
  $gfx.DrawString($chip.label, $chipLblFont,  $chipLblBrush,  ($xC + 46), ($chipsY + 48), $sfLeft)
  $xC += $chipW + $chipGap
}

$botRulePen = New-Object -TypeName System.Drawing.Pen -ArgumentList @($ink, 2)
$gfx.DrawLine($botRulePen, $padX, 580, ($W - $padX), 580)

$footFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Noto Sans TC', 16, $FSR)
$footBrush = New-Object System.Drawing.SolidBrush $muted
$footText  = '資料來源：PTT 論壇、司裁判決書、央通社、自由新聞網、聯合影音網、公視新聞、維基百科'
$gfx.DrawString($footText, $footFont, $footBrush, ($padX - 2), 596, $sfLeft)

$urlFont  = New-Object -TypeName System.Drawing.Font -ArgumentList @('Consolas', 16, $FSB)
$urlBrush = New-Object System.Drawing.SolidBrush $ink
$urlText  = 'kmt-facts.pages.dev'
$urlSize  = $gfx.MeasureString($urlText, $urlFont)
$gfx.DrawString($urlText, $urlFont, $urlBrush, ($W - $padX - $urlSize.Width - 2), 596, $sfLeft)

$outPath = 'D:\BLOG\kmt-facts\og-image.png'
$bmp.Save($outPath, [System.Drawing.Imaging.ImageFormat]::Png)
$bmp.Dispose()
$gfx.Dispose()

$fi = Get-Item $outPath
Write-Output ('SAVED=' + $outPath)
Write-Output ('BYTES=' + $fi.Length)
Write-Output ('WIDTH=' + $fi.Width)
Write-Output ('HEIGHT=' + $fi.Height)
