# ConvertSFileintoFPTDump
Convert files with extensions .s into dump file format specific for EOL

## Build Windows EXE (GitHub Actions)

A GitHub Actions workflow is included to build a standalone Windows executable using PyInstaller.

- Trigger the workflow from the Actions tab (select **Build Windows EXE**) or push to `main`.
- After the run completes, download the `srec-converter-windows` artifact from the workflow run to get `srec-converter.exe`.

Alternatively, run PyInstaller locally on a Windows machine:

```powershell
python -m pip install --upgrade pip pyinstaller
pyinstaller --onefile --name srec-converter srec_converter.py
# built exe will be in the `dist` folder
```

