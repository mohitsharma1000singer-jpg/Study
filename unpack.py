import os, re, sys

paths = []
all_txt = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'proj')]
    for fn in files:
        if fn.lower().endswith('.txt'):
            p = os.path.join(root, fn)
            all_txt.append(p)
            try:
                head = open(p, encoding='utf-8-sig', errors='ignore').read(300)
            except Exception:
                continue
            if '@@@BUNDLE PART' in head:
                paths.append(p)
print('txt files in repo:', all_txt)
if not paths:
    print('ERROR: no code-part txt files found (first line must be @@@BUNDLE PART n/4)')
    sys.exit(1)

parts = {}
total = 0
for p in paths:
    data = open(p, encoding='utf-8-sig').read().replace('\r\n', '\n')
    m = re.search(r'@@@BUNDLE PART (\d+)/(\d+)', data)
    if not m:
        print('ERROR: bad header in', p)
        sys.exit(1)
    parts[int(m.group(1))] = data
    total = int(m.group(2))
missing = [i for i in range(1, total + 1) if i not in parts]
if missing:
    print('ERROR: missing parts', missing, 'found', sorted(parts))
    sys.exit(1)

count = 0
for n in sorted(parts):
    cur = None
    buf = []
    for line in parts[n].split('\n'):
        if line.startswith('@@@FILE: '):
            cur = line[9:].strip()
            buf = []
        elif line.startswith('@@@END'):
            if cur:
                dest = os.path.join('proj', cur)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                with open(dest, 'w', encoding='utf-8', newline='\n') as f:
                    f.write('\n'.join(buf) + '\n')
                count += 1
            cur = None
        elif cur is not None:
            buf.append(line)
print('files written:', count)
if count == 0:
    sys.exit(1)
