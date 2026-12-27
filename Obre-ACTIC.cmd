@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "ACTIC_BASE=http://127.0.0.1:4183/ticourse/"
if not exist "dist\index.html" goto build
if not exist "dist\actic\quadern-actic-3.pdf" goto build
if not exist "node_modules\vite\bin\vite.js" goto install

rem Use this exact build on the same origin to keep the local profile.
node.exe -e "const fs=require('node:fs'); fetch(process.env.ACTIC_BASE,{redirect:'error',signal:AbortSignal.timeout(6000)}).then(r=>r.text()).then(s=>{process.exitCode=Number(s!==fs.readFileSync('dist/index.html','utf8'))}).catch(()=>process.exitCode=1)"
if errorlevel 1 goto serve
echo ACTIC disponible a %ACTIC_BASE%#/actic
if /i "%~1"=="--comprova" exit /b 0
start "" "%ACTIC_BASE%#/actic"
exit /b 0

:serve
if /i "%~1"=="--comprova" exit /b 1
echo Deixa oberta aquesta finestra mentre estudies. Prem Ctrl+C per tancar el servidor.
echo %ACTIC_BASE%#/actic
node.exe node_modules\vite\bin\vite.js preview --host 127.0.0.1 --port 4183 --strictPort --open /ticourse/#/actic
if not errorlevel 1 exit /b 0
echo Comprova que tinguis Node 22 o superior i que el port 4183 estigui lliure.
goto problem

:install
echo Obre un terminal en aquesta carpeta i executa npm ci i npm run build.
goto problem

:build
echo Cal preparar el curs. Consulta docs\actic-verificacio.md i executa npm run build.

:problem
if /i not "%~1"=="--comprova" pause
exit /b 1
