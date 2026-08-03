@echo off
REM run_ps_wrapper.bat - calls the PowerShell wrapper run_converter.ps1
REM Usage: run_ps_wrapper.bat input.txt output.srec [options]

IF "%1"=="" (
  ECHO Usage: %~nx0 input.txt output.srec [--type S3] [--base 0x80008000]
  PAUSE
  EXIT /B 1
)

SET INPUT=%~1
SET OUTPUT=%~2
SHIFT
SHIFT

ECHO Calling PowerShell wrapper...
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0run_converter.ps1" -Input "%INPUT%" -Output "%OUTPUT%" %*
IF %ERRORLEVEL% NEQ 0 (
  ECHO PowerShell script returned %ERRORLEVEL%
  PAUSE
  EXIT /B %ERRORLEVEL%
)
ECHO Done.
PAUSE
