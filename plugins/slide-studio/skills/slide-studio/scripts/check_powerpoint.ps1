param(
    [switch]$Json
)

$ErrorActionPreference = "Stop"
$application = $null
try {
    $path = (Get-ItemProperty -Path "Registry::HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\POWERPNT.EXE" -ErrorAction Stop)."(default)"
    $application = New-Object -ComObject PowerPoint.Application
    $result = [ordered]@{
        available = $true
        executable = $path
        version = $application.Version
        build = $application.Build
    }
    if ($Json) {
        $result | ConvertTo-Json -Compress
    } else {
        $result | Format-List
    }
} catch {
    $result = [ordered]@{
        available = $false
        error = $_.Exception.Message
    }
    if ($Json) {
        $result | ConvertTo-Json -Compress
    } else {
        $result | Format-List
    }
    exit 1
} finally {
    if ($application) {
        $application.Quit()
        [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($application)
    }
}

