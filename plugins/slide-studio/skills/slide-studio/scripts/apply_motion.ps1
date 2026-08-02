param(
    [Parameter(Mandatory = $true)][string]$Deck,
    [Parameter(Mandatory = $true)][string]$Manifest,
    [string]$Output
)

$ErrorActionPreference = "Stop"
$null = [System.Reflection.Assembly]::LoadWithPartialName("Microsoft.Office.Interop.PowerPoint")

function Resolve-EnumValue {
    param([Type]$Type, [string]$Name)
    try {
        return [Enum]::Parse($Type, $Name, $true)
    } catch {
        throw "Valor '$Name' inválido para $($Type.Name)."
    }
}

$sourcePath = (Resolve-Path -LiteralPath $Deck).Path
$manifestPath = (Resolve-Path -LiteralPath $Manifest).Path
$targetPath = if ($Output) {
    [System.IO.Path]::GetFullPath($Output)
} else {
    $sourcePath
}

if ([System.IO.Path]::GetExtension($targetPath).ToLowerInvariant() -ne ".pptx") {
    throw "El archivo de salida debe ser .pptx."
}
if ($targetPath -ne $sourcePath) {
    Copy-Item -LiteralPath $sourcePath -Destination $targetPath -Force
}

$spec = Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
$application = $null
$presentation = $null
$saved = $false
try {
    $application = New-Object -ComObject PowerPoint.Application
    $presentation = $application.Presentations.Open($targetPath, 0, 0, 0)

    if ($spec.clear_existing -eq $true) {
        foreach ($slide in $presentation.Slides) {
            $sequence = $slide.TimeLine.MainSequence
            while ($sequence.Count -gt 0) {
                $sequence.Item(1).Delete()
            }
        }
    }

    foreach ($item in @($spec.transitions)) {
        if ($item.slide -lt 1 -or $item.slide -gt $presentation.Slides.Count) {
            throw "Slide inexistente en transición: $($item.slide)."
        }
        $slide = $presentation.Slides.Item([int]$item.slide)
        $slide.SlideShowTransition.EntryEffect = Resolve-EnumValue ([Microsoft.Office.Interop.PowerPoint.PpEntryEffect]) $item.effect
        if ($item.speed) {
            $slide.SlideShowTransition.Speed = Resolve-EnumValue ([Microsoft.Office.Interop.PowerPoint.PpTransitionSpeed]) $item.speed
        }
        $slide.SlideShowTransition.AdvanceOnClick = -1
        $slide.SlideShowTransition.AdvanceOnTime = 0
        if ($item.advance -and $item.advance -ne "click") {
            throw "Solo se admite avance manual al clic."
        }
    }

    foreach ($item in @($spec.animations)) {
        if ($item.slide -lt 1 -or $item.slide -gt $presentation.Slides.Count) {
            throw "Slide inexistente en animación: $($item.slide)."
        }
        $slide = $presentation.Slides.Item([int]$item.slide)
        try {
            $shape = $slide.Shapes.Item([string]$item.shape)
        } catch {
            throw "Forma '$($item.shape)' inexistente en slide $($item.slide)."
        }
        $effectType = Resolve-EnumValue ([Microsoft.Office.Interop.PowerPoint.MsoAnimEffect]) $item.effect
        $triggerType = Resolve-EnumValue ([Microsoft.Office.Interop.PowerPoint.MsoAnimTriggerType]) $item.trigger
        $levelName = if ($item.level) { $item.level } else { "msoAnimateLevelNone" }
        $levelType = Resolve-EnumValue ([Microsoft.Office.Interop.PowerPoint.MsoAnimateByLevel]) $levelName
        $effect = $slide.TimeLine.MainSequence.AddEffect($shape, $effectType, $levelType, $triggerType)
        if ($null -ne $item.duration) {
            $effect.Timing.Duration = [single]$item.duration
        }
        if ($null -ne $item.delay) {
            $effect.Timing.TriggerDelayTime = [single]$item.delay
        }
    }

    $presentation.Save()
    $saved = $true
} finally {
    if ($presentation) {
        $presentation.Close()
        [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($presentation)
    }
    if ($application) {
        $application.Quit()
        [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($application)
    }
}

if (-not $saved) {
    throw "No se pudo guardar el deck animado."
}
Write-Output $targetPath

