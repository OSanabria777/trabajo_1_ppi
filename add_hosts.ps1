param()

# add_hosts.ps1
# Adds a hosts file entry for development. Run this script as Administrator.

$entry = '127.0.0.1 mi_pagina_web'
$hosts = "$env:SystemRoot\System32\drivers\etc\hosts"

if (-not ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Error "Se requieren privilegios de administrador. Ejecuta PowerShell como Administrador e inténtalo de nuevo."
    exit 1
}

try {
    $content = Get-Content -Path $hosts -ErrorAction Stop
} catch {
    Write-Error "No se pudo leer ${hosts}: ${_}"
    exit 1
}

if ($content -contains $entry) {
    Write-Host "La entrada ya existe en hosts: $entry"
} else {
    try {
        Add-Content -Path $hosts -Value $entry
        Write-Host "Entrada agregada al hosts: $entry"
    } catch {
        Write-Error "No se pudo escribir en ${hosts}: ${_}"
        exit 1
    }
}
