# Project 001 - Environment Initialization

$projectRoot = Split-Path -Parent $PSScriptRoot

# Define source locations
$dataPath = Join-Path $projectRoot "data/raw/customer_support_tickets.csv"

$functionPath = Join-Path $projectRoot "src/analysis/Get-TicketPerformance.ps1"

# Validate source availability
if (-not (Test-Path $dataPath)) {
    throw "Source dataset not found."
}

# Load dataset
$tickets = @(Import-Csv $dataPath -ErrorAction Stop)

# Validate dataset
if ($tickets.Count -eq 0) {
    throw "Dataset contains no records."
}

# Load analytical functions
. $functionPath

# Display initialization summary
Write-Host "Project 001 initialized successfully." -ForegroundColor Green
Write-Host "Records loaded: $($tickets.Count)"
Write-Host "Analytical function loaded."