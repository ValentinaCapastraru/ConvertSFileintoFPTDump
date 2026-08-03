REM run_converter.bat - wrapper to run srec_converter.py
@echo off
:: Usage: run_converter.bat input.txt output.srec [options]
:: Example: run_converter.bat sample_input.txt out.srec -t S3 --base 0x80008000

:: Resolve script directory
SET "SCRIPT_DIR=%~dp0"

:: First two args are input and output
IF "%1"=="" (
  ECHO Usage: %~nx0 input.txt output.srec [--type S3] [--base 0x80008000]
  PAUSE
  EXIT /B 1
)

SET INPUT=%~1
SET OUTPUT=%~2

REM Shift arguments so remaining flags can be passed through
SHIFT
SHIFT

REM Build command
SET CMD=python "%SCRIPT_DIR%srec_converter.py" -i "%INPUT%" -o "%OUTPUT%" %*
ECHO Running: %CMD%
%CMD%
IF %ERRORLEVEL% NEQ 0 (
  ECHO Converter returned error %ERRORLEVEL%
  PAUSE
  EXIT /B %ERRORLEVEL%
)
ECHO Done.
PAUSE
