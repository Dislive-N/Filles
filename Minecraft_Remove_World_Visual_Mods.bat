@echo off
setlocal
chcp 65001 >nul
title Minecraft - remove the requested 15 files
set "MODS_DIR=%~dp0"

echo ============================================================
echo Minecraft - exact file list (15 entries)
echo ============================================================
echo.
echo This BAT checks ONLY the exact filenames from your list.
echo Other versions of Sodium and Mod Menu will NOT be touched.
echo Missing files will simply be skipped.
echo.
echo Mods folder: "%MODS_DIR%"
echo.
choice /C YN /M "Check the 15 exact filenames and move matches to Recycle Bin"
if errorlevel 2 goto cancelled

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; try { Add-Type -AssemblyName Microsoft.VisualBasic -ErrorAction Stop; $dir=$env:MODS_DIR; if(-not (Test-Path -LiteralPath $dir -PathType Container)){ throw ('Mods folder not found: '+$dir) }; $names=@('blur-fabric-6.3.1+1.21.11.jar','continuity-3.0.1-beta.1+1.21.11.jar','entity_model_features-3.2.4-1.21.11-fabric.jar','entity_texture_features_1.21.11-fabric-7.1.jar','lambdynamiclights-4.9.1+1.21.11.jar','eg_particle_interactions-v0.9.1-fabric-mc1.21.11.jar','ParticleEffects-1.5.0+1.21.11+fabric.jar','particlerain-4.0.0-beta.10+1.21.11-fabric.jar','particular-1.21.11-Fabric-1.3.2.jar','physics-mod-3.1.40-mc-1.21.11-fabric.jar','visuality-0.7.13+1.21.11.jar','wakes-0.5.1+1.21.11.jar','sound-physics-remastered-fabric-1.21.11-1.5.1.jar','modmenu-17.0.1-beta.1.jar','sodium-fabric-0.8.14-beta.2+mc1.21.11.jar'); $found=@(); $missing=@(); foreach($n in $names){$p=Join-Path $dir $n; if(Test-Path -LiteralPath $p -PathType Leaf){$found+=,$p}else{$missing+=,$n}}; Write-Host ''; Write-Host ('Found exact files: '+$found.Count+' of '+$names.Count) -ForegroundColor Cyan; foreach($p in $found){Write-Host ('  FOUND: '+[IO.Path]::GetFileName($p))}; foreach($n in $missing){Write-Host ('  NOT FOUND (skipped): '+$n) -ForegroundColor Yellow}; if($found.Count -eq 0){Write-Host 'No exact matches. Nothing was moved.' -ForegroundColor Yellow; exit 0}; Write-Host ''; $moved=0; $failed=0; foreach($p in $found){try{[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($p,[Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,[Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin); Write-Host ('MOVED TO RECYCLE BIN: '+[IO.Path]::GetFileName($p)) -ForegroundColor Green; $moved++}catch{Write-Host ('FAILED: '+[IO.Path]::GetFileName($p)+' -- '+$_.Exception.Message) -ForegroundColor Red; $failed++}}; Write-Host ''; Write-Host ('RESULT: moved='+$moved+'; skipped='+$missing.Count+'; failed='+$failed); if($failed -gt 0){exit 1}}catch{Write-Host ('SCRIPT ERROR: '+$_.Exception.Message) -ForegroundColor Red; exit 1}"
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
