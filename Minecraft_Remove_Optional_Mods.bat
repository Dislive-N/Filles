@echo off
setlocal
chcp 65001 >nul
title Minecraft - remove optional mods

rem Place this BAT file directly inside the Minecraft mods folder.
set "MODS_DIR=%~dp0"

echo ============================================================
echo Minecraft optional-mod cleanup
echo ============================================================
echo.
echo This script will move the following 7 JAR files to the
echo Windows Recycle Bin (it will NOT permanently delete them):
echo.
echo appleskin-fabric-mc1.21.11-3.0.8.jar
echo betterstats-5.1.0+fabric-1.21.11.jar
echo tcdcommons-5.1.0+fabric-1.21.11.jar
echo litematica-fabric-1.21.11-0.26.12.jar
echo malilib-fabric-1.21.11-0.27.16.jar
echo schematicpreview-0.0.16+1.21.11.jar
echo placeholder-api-2.8.2+1.21.10.jar
echo.
echo Target folder: "%MODS_DIR%"
echo.
choice /C YN /M "Move these files to the Recycle Bin"
if errorlevel 2 goto cancelled

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; Add-Type -AssemblyName Microsoft.VisualBasic; $base=$env:MODS_DIR; $files=@('appleskin-fabric-mc1.21.11-3.0.8.jar','betterstats-5.1.0+fabric-1.21.11.jar','tcdcommons-5.1.0+fabric-1.21.11.jar','litematica-fabric-1.21.11-0.26.12.jar','malilib-fabric-1.21.11-0.27.16.jar','schematicpreview-0.0.16+1.21.11.jar','placeholder-api-2.8.2+1.21.10.jar'); $moved=0; $missing=0; $failed=0; foreach($name in $files){ $path=Join-Path $base $name; if(Test-Path -LiteralPath $path -PathType Leaf){ try{ [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($path,[Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,[Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin); Write-Host ('Moved to Recycle Bin: '+$name); $moved++ } catch{ Write-Host ('FAILED: '+$name+' - '+$_.Exception.Message); $failed++ } } else { Write-Host ('Not found, skipped: '+$name); $missing++ } }; Write-Host ''; Write-Host ('Moved: '+$moved+' | Not found: '+$missing+' | Failed: '+$failed); Read-Host 'Press Enter to close'"
if errorlevel 1 (
    echo.
    echo PowerShell reported an error. Check the messages above.
    pause
)
goto end

:cancelled
echo.
echo Cancelled. No files were moved.
pause

:end
endlocal
