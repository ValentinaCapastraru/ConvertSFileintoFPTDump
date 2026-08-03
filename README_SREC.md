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

Input example lines supported:

```
00000000 : 0D0040037B00F0FA1B4F55F560F2D...
00000020 : 7B60CCF81B3F87FB742F7BA04FF11...
```
