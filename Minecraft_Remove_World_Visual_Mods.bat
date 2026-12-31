@echo off
setlocal
chcp 65001 >nul
title Minecraft - remove world visual mods

rem Put this BAT directly inside the Minecraft mods folder.
set "MODS_DIR=%~dp0"

echo ============================================================
echo Minecraft - remove in-world visual effects
echo ============================================================
echo.
echo The following 13 mods will be moved to the Windows Recycle Bin:
echo.
echo physics-mod-3.1.40-mc-1.21.11-fabric.jar
echo eg_particle_interactions-v0.9.1-fabric-mc1.21.11.jar
echo particlerain-4.0.0-beta.10+1.21.11-fabric.jar
echo particular-1.21.11-Fabric-1.3.2.jar
echo visuality-0.7.13+1.21.11.jar
echo wakes-0.5.1+1.21.11.jar
echo lambdynamiclights-4.9.1+1.21.11.jar
echo vectorientation-1.1-1.21.10.jar
echo CameraOverhaul-v2.1.1-fabric+mc[1.21.11].jar
echo HMI 5.1.1 (1.21.11).jar
echo continuity-3.0.1-beta.1+1.21.11.jar
echo entity_model_features-3.2.4-1.21.11-fabric.jar
echo entity_texture_features_1.21.11-fabric-7.1.jar
echo.
echo Sodium, sounds, interface mods and library mods will stay.
echo Folder: "%MODS_DIR%"
echo.
choice /C YN /M "Continue"
if errorlevel 2 goto cancelled

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Add-Type -AssemblyName Microsoft.VisualBasic; $base=$env:MODS_DIR; $files=@('physics-mod-3.1.40-mc-1.21.11-fabric.jar','eg_particle_interactions-v0.9.1-fabric-mc1.21.11.jar','particlerain-4.0.0-beta.10+1.21.11-fabric.jar','particular-1.21.11-Fabric-1.3.2.jar','visuality-0.7.13+1.21.11.jar','wakes-0.5.1+1.21.11.jar','lambdynamiclights-4.9.1+1.21.11.jar','vectorientation-1.1-1.21.10.jar','CameraOverhaul-v2.1.1-fabric+mc[1.21.11].jar','HMI 5.1.1 (1.21.11).jar','continuity-3.0.1-beta.1+1.21.11.jar','entity_model_features-3.2.4-1.21.11-fabric.jar','entity_texture_features_1.21.11-fabric-7.1.jar'); $moved=0; $missing=0; $failed=0; foreach($name in $files){ $path=Join-Path $base $name; if(Test-Path -LiteralPath $path -PathType Leaf){ try{ [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($path,[Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,[Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin); Write-Host ('Moved to Recycle Bin: '+$name); $moved++ } catch{ Write-Host ('FAILED: '+$name+' - '+$_.Exception.Message); $failed++ } } else { Write-Host ('Not found, skipped: '+$name); $missing++ } }; Write-Host ''; Write-Host ('Moved: '+$moved+' | Not found: '+$missing+' | Failed: '+$failed); if($failed -gt 0){ exit 2 }"
if errorlevel 1 (
    echo.
    echo ERROR: Some files could not be moved. Read the PowerShell messages above.
    pause
    goto end
)

echo.
echo Finished. Files found were moved to the Windows Recycle Bin.
echo Files that were not found were skipped.
pause
goto end

:cancelled
echo.
echo Cancelled. No files were moved.
pause

:end
endlocal
