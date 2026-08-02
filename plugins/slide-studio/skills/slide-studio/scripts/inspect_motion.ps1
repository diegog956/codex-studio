param(
    [Parameter(Mandatory = $true)][string]$Deck,
    [Parameter(Mandatory = $true)][string]$Output
)

$ErrorActionPreference = "Stop"
$null = [System.Reflection.Assembly]::LoadWithPartialName("Microsoft.Office.Interop.PowerPoint")

$deckPath = (Resolve-Path -LiteralPath $Deck).Path
$outputPath = [System.IO.Path]::GetFullPath($Output)
$application = $null
$presentation = $null
try {
    $application = New-Object -ComObject PowerPoint.Application
    $presentation = $application.Presentations.Open($deckPath, -1, 0, 0)
    $slides = @()
    foreach ($slide in $presentation.Slides) {
        $effects = @()
        $sequence = $slide.TimeLine.MainSequence
        for ($index = 1; $index -le $sequence.Count; $index++) {
            $effect = $sequence.Item($index)
            $effects += [ordered]@{
                order = $index
                shape = $effect.Shape.Name
                effect = [Enum]::GetName([Microsoft.Office.Interop.PowerPoint.MsoAnimEffect], [int]$effect.EffectType)
                trigger = [Enum]::GetName([Microsoft.Office.Interop.PowerPoint.MsoAnimTriggerType], [int]$effect.Timing.TriggerType)
                duration = $effect.Timing.Duration
                delay = $effect.Timing.TriggerDelayTime
            }
        }
        $slides += [ordered]@{
            slide = $slide.SlideIndex
            transition = [Enum]::GetName(
                [Microsoft.Office.Interop.PowerPoint.PpEntryEffect],
                [int]$slide.SlideShowTransition.EntryEffect
            )
            animations = $effects
        }
    }
    $result = [ordered]@{
        deck = $deckPath
        slideCount = $presentation.Slides.Count
        slides = $slides
    }
    $directory = Split-Path -Parent $outputPath
    if ($directory) {
        New-Item -ItemType Directory -Force -Path $directory | Out-Null
    }
    $result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $outputPath -Encoding UTF8
    Write-Output $outputPath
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

