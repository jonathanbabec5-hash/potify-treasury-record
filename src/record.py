from urllib.parse import urlsplit
from pathlib import Path
import json
import argparse

def validate(record):
    if record.get('state') not in {'pending', 'reported'}:
        raise ValueError('Use pending or reported')
    if not record.get('asset') or not record.get('claim'):
        raise ValueError('Supply an asset and claim')
    if record['state'] == 'reported':
        slot = record.get('slot')
        ref = urlsplit(record.get('reference') or '')
        if type(slot) is not int or slot <= 0 or ref.scheme != 'https' or ref.hostname not in {'explorer.solana.com', 'solscan.io'} or not ref.path.startswith('/tx/') or len(ref.path) <= 4:
            raise ValueError('A reported claim requires a positive slot and a transaction link')
    return record['state']

def explain(record):
    lines = [validate(record)]
    if record.get('slot') is None:
        lines.append('slot missing')
    if not record.get('reference'):
        lines.append('transaction reference missing')
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Check the shape of a local treasury record.')
    parser.add_argument('record', type=Path)
    parser.add_argument('--explain', action='store_true', help='List missing evidence beside the state')
    args = parser.parse_args()
    record = json.loads(args.record.read_text(encoding='utf-8'))
    print(explain(record) if args.explain else validate(record))
