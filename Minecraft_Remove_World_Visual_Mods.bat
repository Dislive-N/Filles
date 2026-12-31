@echo off
setlocal
chcp 65001 >nul
title Minecraft - remove selected visual mods
set "MODS_DIR=%~dp0"

echo ============================================================
echo Minecraft - remove selected visual and world-effect mods
echo ============================================================
echo.
echo This script searches the actual JAR names in this folder.
echo It will NOT remove Sodium, Mod Menu, sound packs, or libraries.
echo.
echo Mods folder: "%MODS_DIR%"
echo.
choice /C YN /M "Find matching mods and move them to the Recycle Bin"
if errorlevel 2 goto cancelled

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; try { Add-Type -AssemblyName Microsoft.VisualBasic -ErrorAction Stop; $dir=$env:MODS_DIR; if(-not (Test-Path -LiteralPath $dir -PathType Container)){ throw ('Mods folder not found: '+$dir) }; $patterns=@('blur-*.jar','continuity-*.jar','entity_model_features-*.jar','entity_texture_features_*.jar','lambdynamiclights-*.jar','eg_particle_interactions-*.jar','ParticleEffects-*.jar','particlerain-*.jar','particular-*.jar','physics-mod-*.jar','visuality-*.jar','wakes-*.jar','sound-physics-remastered-*.jar','CameraOverhaul-*.jar','HMI *.jar','vectorientation-*.jar'); $files=@(); foreach($f in (Get-ChildItem -LiteralPath $dir -File -Filter '*.jar')) { $match=$false; foreach($p in $patterns) { if($f.Name -like $p) { $match=$true; break } }; if($match) { $files+=,$f } }; Write-Host ''; Write-Host ('Found '+$files.Count+' matching mod(s):') -ForegroundColor Cyan; foreach($f in $files) { Write-Host ('  '+$f.Name) }; if($files.Count -eq 0) { Write-Host 'No matching files found. Nothing was changed.' -ForegroundColor Yellow; exit 0 }; Write-Host ''; $moved=0; $failed=0; foreach($f in $files) { try { [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($f.FullName,[Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,[Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin); Write-Host ('MOVED TO RECYCLE BIN: '+$f.Name) -ForegroundColor Green; $moved++ } catch { Write-Host ('FAILED: '+$f.Name+' -- '+$_.Exception.Message) -ForegroundColor Red; $failed++ } }; Write-Host ''; Write-Host ('RESULT: moved='+$moved+'; failed='+$failed); if($failed -gt 0) { exit 1 } } catch { Write-Host ('SCRIPT ERROR: '+$_.Exception.Message) -ForegroundColor Red; exit 1 }"
if errorlevel 1 (
    echo.
    echo An error occurred. Read the PowerShell error above.
    pause
    goto end
)

echo.
echo Finished. Review the report above.
pause
goto end

:cancelled
echo.
echo Cancelled. No files were moved.
pause

:end
endlocal
