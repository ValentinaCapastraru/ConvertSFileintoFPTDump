param(
    [Parameter(Mandatory=$true)][string]$Input,
    [Parameter(Mandatory=$true)][string]$Output,
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$Remaining
)

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$python = "python"
$scriptPath = Join-Path $ScriptDir 'srec_converter.py'

Write-Host "Running converter with: input=$Input output=$Output Remaining=$Remaining"

try {
    & $python $scriptPath -i $Input -o $Output @Remaining
    exit $LASTEXITCODE
} catch {
    Write-Error "Failed to run converter: $_"
    exit 1
}
