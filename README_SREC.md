# S-record converter

Simple helper to convert address:hex dumps into Motorola S-record files.

Usage:

```bash
python3 srec_converter.py -i input.txt -o output.srec
```

Options:
- `-t S1|S2|S3` force record type; otherwise auto-detected from highest address.
- `--max-data N` change maximum data bytes per S-record (default 32).

Installation:

```bash
python3 -m pip install --user .
# or for editable dev install
python3 -m pip install --user -e .
```

After installing, run the console command:

```bash
srec-converter -i input.txt -o output.srec -t S3 --base 0x80008000
```

Notes:
- The project has no external dependencies (pure Python stdlib).
- The script is also runnable directly: `python3 srec_converter.py ...`.

Windows instructions
--------------------

1) Run with the included BAT wrapper (no install required):

```powershell
run_converter.bat sample_input.txt out.srec -t S3 --base 0x80008000
```

2) PowerShell wrapper (for PowerShell users):

```powershell
run_ps_wrapper.bat sample_input.txt out.srec -t S3 --base 0x80008000
```

This calls `run_converter.ps1` which forwards arguments to the Python script.

If you see an execution policy error when running PowerShell, run PowerShell as Administrator and execute:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

3) Build a standalone Windows EXE with PyInstaller (on Windows machine):

```powershell
# optional: create venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pyinstaller
pyinstaller --onefile --name srec-converter srec_converter.py
# result: dist\srec-converter.exe
.
# run:
dist\srec-converter.exe -i sample_input.txt -o out.srec -t S3 --base 0x80008000
```

To include data files in the EXE:

```powershell
pyinstaller --onefile --name srec-converter --add-data "sample_input.txt;." srec_converter.py
```

Distribution (zip)
------------------

The repository contains `srec_converter.zip` with the script, README, wrappers and a sample input. Download and unzip on Windows, then run one of the wrappers above.


Input example lines supported:

```
00000000 : 0D0040037B00F0FA1B4F55F560F2D...
00000020 : 7B60CCF81B3F87FB742F7BA04FF11...
```
