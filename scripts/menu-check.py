#!/usr/bin/env python3
"""Exercise the historical console workflow using only a disposable catalog."""
from pathlib import Path
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
java = shutil.which('java')
javac = shutil.which('javac')
if not java:
    raise SystemExit('A JDK is required.')
compiler = [javac] if javac else [java, '-m', 'jdk.compiler/com.sun.tools.javac.Main']
original = (root / 'titles.txt').read_bytes()
with tempfile.TemporaryDirectory(prefix='library-manager-menu-') as directory:
    work = Path(directory)
    classes = work / 'classes'
    classes.mkdir()
    subprocess.run(compiler + ['-d', str(classes)] + [str(p) for p in sorted(root.glob('*.java'))], check=True)
    catalog = work / 'titles.txt'
    catalog.write_bytes(original)

    def run(commands, expected):
        result = subprocess.run([java, '-cp', str(classes), 'Project1.LibraryManager'],
                                cwd=work, input=commands + '\n9\n', text=True,
                                capture_output=True, timeout=20, check=True)
        for text in expected + ['Thank you for using my program. Bye!']:
            if text not in result.stdout:
                raise AssertionError(f'Missing output {text!r}: {result.stdout[-1500:]}')
        if result.stderr:
            raise AssertionError(result.stderr)

    run('2\nB-333-333-333', ['Title found:', 'Data Science'])
    run('3\nData Science', ['List of titles found:1', 'Data Science'])
    run('4\n2020', ['List of titles found:1', 'Engineering Your Future'])
    run('not-a-menu-number\n99\n2\ninvalid\n4\nnot-a-year\n4\n1899',
        ['Invalid operation. Try again.', 'Invalid Call Number', 'Must be a valid integer', 'Invalid Year.'])
    run('2\nB-999-999-999\n3\nMissing Test Title', ['Title not found.', 'no titles found.'])
    run('5\nSynthetic Test Book\nTest Publisher\n2020\n1\nbook\nB-999-999-999\nTest Author\n1234567890',
        ['Title added successfully.'])
    saved = catalog.read_text().splitlines()
    if saved[-7:] != ['B-999-999-999', 'Synthetic Test Book', 'Test Publisher', '2020', '1', 'Test Author', '1234567890']:
        raise AssertionError('Added book was not saved with all fields.')
    run('2\nB-999-999-999', ['Synthetic Test Book', 'Test Author', '1234567890'])
    run('6\nB-999-999-999', ['Title removed successfully.'])
    if catalog.read_text().splitlines() != original.decode().splitlines():
        raise AssertionError('Add/remove did not preserve the original catalog records.')
    records = [original.decode().splitlines()[i:i + 7] for i in range(0, len(original.decode().splitlines()), 7)]
    catalog.write_text('\n'.join(field for record in reversed(records) for field in record) + '\n')
    run('7', ['Data Science', 'IEEE Transactions on Computers'])
    saved = catalog.read_text().splitlines()
    years = [int(saved[i]) for i in range(3, len(saved), 7)]
    if years != sorted(years):
        raise AssertionError('Sorted catalog years are not ascending.')
    run('8', ['List of titles found:', 'IEEE Transactions on Computers'])

if (root / 'titles.txt').read_bytes() != original:
    raise AssertionError('Tracked catalog changed.')
print('PASS: 10 disposable console sessions; search, invalid input, add/restart/remove, sort and restoration; original catalog unchanged.')
