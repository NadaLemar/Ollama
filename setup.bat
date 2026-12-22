@echo off
title YouTube AI Setup
echo [1/2] Checking Ollama...
ollama --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Ollama not found. Please install it from https://ollama.com/download
    pause
    exit
)
echo [2/2] Pulling YouTube Optimized Model...
ollama pull llama3
echo.
echo =====================================================
echo SETUP COMPLETE! Now run 'python main.py'
echo =====================================================
pause
