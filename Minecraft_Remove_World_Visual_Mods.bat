@echo off
setlocal
chcp 65001 >nul
title Minecraft - remove world visual mods
set "MODS_DIR=%~dp0"

echo ============================================================
echo Minecraft - remove in-world visual mods
echo ============================================================
echo.
echo This script searches by filename pattern, so minor version
echo differences will NOT prevent files from being found.
echo.
echo It will move these mod groups to the Windows Recycle Bin:
echo Physics, particles, weather, water effects, dynamic lights,
echo falling-block effects, camera/hand animations and custom
echo connected/entity textures.
echo.
echo It will NOT remove Sodium, sound mods, interface mods,
echo or library/dependency mods.
echo.
echo Mods folder: "%MODS_DIR%"
echo.
choice /C YN /M "Search and move matching mods to Recycle Bin"
if errorlevel 2 goto cancelled

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; try { Add-Type -AssemblyName Microsoft.VisualBasic -ErrorAction Stop; $dir=$env:MODS_DIR; if(-not (Test-Path -LiteralPath $dir -PathType Container)){ throw ('Mods folder not found: '+$dir) }; $patterns=@('physics-mod-*.jar','eg_particle_interactions-*.jar','particlerain-*.jar','particular-*.jar','visuality-*.jar','wakes-*.jar','lambdynamiclights-*.jar','vectorientation-*.jar','CameraOverhaul-*.jar','HMI *.jar','continuity-*.jar','entity_model_features-*.jar','entity_texture_features_*.jar'); $files=@(Get-ChildItem -LiteralPath $dir -File -Filter '*.jar' | Where-Object { $n=$_.Name; $match=$false; foreach($p in $patterns){ if($n -like $p){$match=$true} }; $match } | Sort-Object -Property FullName -Unique); Write-Host ''; Write-Host ('Found '+$files.Count+' matching mod(s) in: '+$dir); foreach($f in $files){Write-Host ('  '+$f.Name)}; if($files.Count -eq 0){Write-Host 'No matching files found. Nothing was changed.' -ForegroundColor Yellow; exit 0}; Write-Host ''; $moved=0; $failed=0; foreach($f in $files){try{[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($f.FullName,[Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,[Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin); Write-Host ('MOVED TO RECYCLE BIN: '+$f.Name) -ForegroundColor Green; $moved++}catch{Write-Host ('FAILED: '+$f.Name+' -- '+$_.Exception.Message) -ForegroundColor Red; $failed++}}; Write-Host ''; Write-Host ('RESULT: moved='+$moved+'; failed='+$failed); if($failed -gt 0){exit 1} } catch { Write-Host ('SCRIPT ERROR: '+$_.Exception.Message) -ForegroundColor Red; exit 1 }"
if errorlevel 1 (
    echo.
    echo The script returned an error. Read the red error message above.
    pause
    goto end
)

echo.
echo Completed. Check the report above.
pause
goto end

:cancelled
echo.
echo Cancelled. No files were moved.
pause

:end
endlocal
