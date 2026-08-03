#!/usr/bin/env python3
"""
Simple converter: address:data dump -> Motorola S-records (S1/S2/S3 auto-detect).

Usage: python3 srec_converter.py -i input.txt -o output.srec

Input line formats supported:
  00001000 : DE AD BE EF 01 02
  00001000:DEADBEEF0102
  00001000 DE AD BE EF

The script detects the required S-record type from highest address if --type is not given.
"""
import argparse
import re
import sys
from typing import List, Tuple


def parse_lines(lines: List[str]) -> List[Tuple[int, bytes]]:
    entries = []
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        # Allow optional address: data or address : data or address data
        m = re.match(r'^([0-9A-Fa-f]+)\s*:?\s*(.*)$', ln)
        if not m:
            continue
        addr_s, data_s = m.group(1), m.group(2)
        # If data_s contains a colon (like S-record input), skip
        if data_s.upper().startswith('S'):
            continue
        # Remove spaces from data and non-hex chars
        data_hex = re.sub(r'[^0-9A-Fa-f]', '', data_s)
        if not data_hex:
            continue
        # If odd length, that's an error — skip trailing nibble
        if len(data_hex) % 2 != 0:
            data_hex = data_hex[:-1]
        try:
            addr = int(addr_s, 16)
        except ValueError:
            continue
        data = bytes.fromhex(data_hex)
        if data:
            entries.append((addr, data))
    return entries


def detect_srec_type(entries: List[Tuple[int, bytes]]) -> str:
    max_addr = 0
    for addr, data in entries:
        if addr + len(data) - 1 > max_addr:
            max_addr = addr + len(data) - 1
    if max_addr <= 0xFFFF:
        return 'S1'
    if max_addr <= 0xFFFFFF:
        return 'S2'
    return 'S3'


def checksum_byte(bytes_seq: bytes) -> int:
    s = sum(bytes_seq) & 0xFF
    return (~s) & 0xFF


def make_srec(record_type: str, address: int, data: bytes, addr_len: int) -> str:
    # record_type like 'S1' (we'll produce type digit only)
    # addr_len in bytes: 2,3,4
    rec_digit = record_type[1]
    count = 1 + addr_len + len(data)  # count byte itself is included in checksum and record
    # count value is number of bytes after count, including address and data and checksum
    count_val = addr_len + len(data) + 1
    parts = [count_val.to_bytes(1, 'big')]
    parts.append(address.to_bytes(addr_len, 'big'))
    if data:
        parts.append(data)
    combined = b''.join(parts)
    chk = checksum_byte(combined)
    # format
    body = combined + bytes([chk])
    return 'S' + rec_digit + ''.join(f'{b:02X}' for b in body)


def write_srec(entries: List[Tuple[int, bytes]], out_file: str, srec_type: str = None, max_data_len: int = 32, base: int = 0):
    if not entries:
        raise SystemExit('No data parsed from input')
    if srec_type is None:
        srec_type = detect_srec_type(entries)
    addr_len = {'S1':2, 'S2':3, 'S3':4}[srec_type]

    # Build lines: for each block, chunk into max_data_len
    lines = []
    # header S0 with filename as 0-length data
    header = make_srec('S0', 0, b'PythonSRec', 2)
    lines.append(header)

    for addr, data in entries:
        offset = 0
        while offset < len(data):
            chunk = data[offset:offset+max_data_len]
            rec = make_srec(srec_type, base + addr + offset, chunk, addr_len)
            lines.append(rec)
            offset += len(chunk)

    # termination record: S9 for S1, S8 for S2, S7 for S3
    term_map = {'S1':'S9','S2':'S8','S3':'S7'}
    term_type = term_map[srec_type]
    term_addr_len = {'S9':2,'S8':3,'S7':4}[term_type]
    term = make_srec(term_type, 0, b'', term_addr_len)
    lines.append(term)

    with open(out_file, 'w') as f:
        f.write('\n'.join(lines) + '\n')


def main():
    p = argparse.ArgumentParser(description='Convert address:data dump to Motorola S-records')
    p.add_argument('-i','--input', required=True)
    p.add_argument('-o','--output', required=True)
    p.add_argument('-t','--type', choices=['S1','S2','S3'], help='Force S-record type')
    p.add_argument('--max-data', type=int, default=32, help='Max data bytes per S-record')
    p.add_argument('--base', default='0', help='Hex base address to add to each record (e.g. 0x80008000)')
    args = p.parse_args()

    with open(args.input, 'r') as fh:
        lines = fh.readlines()
    entries = parse_lines(lines)
    if not entries:
        print('No entries parsed. Check input format.', file=sys.stderr)
        sys.exit(1)
    try:
        base = int(str(args.base), 0)
    except Exception:
        print('Invalid base value', file=sys.stderr)
        sys.exit(2)
    write_srec(entries, args.output, args.type, args.max_data, base)
    print(f'Wrote {args.output} with type {args.type or detect_srec_type(entries)} base=0x{base:08X}')


if __name__ == '__main__':
    main()
