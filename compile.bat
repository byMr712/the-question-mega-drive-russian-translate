@echo off
rem Сборка русской версии The Question.
rem
rem Переменные окружения (необязательные):
rem   C4J_ENGINE  путь к choice4genesis (папка с index.js)
rem   SGDK_DIR    путь к SGDK 1.70
rem   IM_DIR      путь к ImageMagick (папка с identify.exe и convert.exe)
rem
rem Требуется: Python 3 + Pillow, Node.js.

if "%C4J_ENGINE%"=="" set C4J_ENGINE=..\..\choice4genesis
if "%SGDK_DIR%"=="" set SGDK_DIR=..\..\sgdk170
if "%IM_DIR%"=="" set IM_DIR=..\..\ImageMagick-7.0.10-53-portable-Q16-x86

py tools\rusify.py || exit /b 1
node "%C4J_ENGINE%\index.js" transpile the-question --project-dir build --sgdk-dir "%SGDK_DIR%" --imagemagick-dir "%IM_DIR%" -- compile
