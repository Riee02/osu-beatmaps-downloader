@echo off
setlocal enabledelayedexpansion
title osu! Beatmap Downloader

:menu
cls
echo ----------------osu! Beatmap Downloader (osu.direct)----------------
echo.
echo Enter the beatmaps ID (separate with spaces if there is more than one)
echo Example: 123456 654321 111222
echo.
set /p ids="ID Beatmap: "

if "%ids%"=="" (
    echo.
    echo The ID cannot be empty!
    pause
    goto menu
)

echo.
python "%~dp0BeatmapsApi.py" %ids%

echo.
echo ===============================================
set /p again="Download again? (y/n): "
if /i "%again%"=="y" goto menu

echo.
echo Done. Press any key to exit...
pause >nul
