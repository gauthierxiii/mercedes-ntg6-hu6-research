"""Offline fixtures for the browser archive parser. Requires Node 22+."""
import io
import json
import pathlib
import shutil
import subprocess
import tarfile
import tempfile
import unittest
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = 'var/opt/remoteui/configuration/CarPlay/carplay25.ini'
INI = b'[Projection]\ndisplayWidth=1280\ndisplayHeight=708\n'
JS = """
const {scan}=require('./site/assets/backup-analyzer.js');
const input=new Blob([require('fs').readFileSync(process.argv[1])]);
scan(input).then(data=>console.log(JSON.stringify(data))).catch(e=>console.log(JSON.stringify({error:e.message})));
"""


def scan(data):
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder)/'sample'
        path.write_bytes(data)
        return json.loads(subprocess.check_output(['node', '-e', JS, str(path)], cwd=ROOT))


def tar(mode='w'):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode=mode) as archive:
        for path, body in [(NAME, INI), ('opt/remoteui/bin/RemoteUI', b'dummy'),
                           ('../carplay25.ini', INI), ('other.txt', b'private'),
                           ('long/' * 24 + 'aap.ini', INI)]:
            entry = tarfile.TarInfo(path)
            entry.size = len(body)
            archive.addfile(entry, io.BytesIO(body))
        link = tarfile.TarInfo('link/aap39.ini')
        link.type = tarfile.SYMTYPE
        link.linkname = 'other.txt'
        archive.addfile(link)
    return output.getvalue()


def zipped(method, data=INI):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', compression=method) as archive:
        archive.writestr(NAME, data)
        archive.writestr('opt/remoteui/lib/libconn_carplay.so', b'dummy')
        archive.writestr('ignore.zip', b'private')
    return buf.getvalue()


@unittest.skipUnless(shutil.which('node'), 'Requires Node 22+')
class ArchiveTests(unittest.TestCase):
    def test_tar_and_tgz(self):
        for mode in ('w', 'w:gz'):
            rows = scan(tar(mode))['found']
            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[0]['text'], INI.decode())
            self.assertNotIn('text', rows[1])
            self.assertEqual(rows[2]['name'], 'aap.ini')
            self.assertNotIn('text', rows[3])
            self.assertNotIn('private', str(rows))

    def test_zip(self):
        for method in (zipfile.ZIP_DEFLATED, zipfile.ZIP_STORED):
            rows = scan(zipped(method, INI.decode().encode('utf-16')))['found']
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]['text'], INI.decode())
            self.assertNotIn('text', rows[1])

    def test_bad_tar(self):
        for data in (tar()[:520], b'X'+tar()[1:], tar('w:gz')[:-4]):
            self.assertIn('error', scan(data))

    def test_bad_zip(self):
        data = zipped(zipfile.ZIP_STORED)
        self.assertIn('error', scan(data.replace(b'1280', b'1380')))
        self.assertIn('error', scan(data[:-20]))

    def test_large_ini(self):
        entry = scan(zipped(zipfile.ZIP_DEFLATED, b'x' * 1048577))['found'][0]
        self.assertNotIn('text', entry)

    def test_hash_uncompressed_components(self):
        import hashlib
        for data in (tar(), tar('w:gz'), zipped(zipfile.ZIP_DEFLATED)):
            rows = scan(data)['found']
            self.assertEqual(rows[1]['hash'], hashlib.sha256(b'dummy').hexdigest())
            self.assertEqual(rows[0]['hash'], hashlib.sha256(INI).hexdigest())
            self.assertNotIn('dummy', str(rows))
            if len(rows) == 4:
                self.assertNotIn('hash', rows[3])

    def test_comparison(self):
        subprocess.run(['node', '-e', """
const {compare}=require('./site/assets/backup-analyzer.js');
const assert=require('node:assert/strict');
const x={name:'remoteui',hash:'a',size:10}, y={...x,hash:'b'};
const result=(a,b)=>compare(a,b).find(r=>r.name==='RemoteUI').result;
assert.equal(result([x],[x]),'Identical');
assert.equal(result([x],[y]),'Changed');
assert.equal(result([x],[]),'Unknown');
assert.equal(result([x,x],[y]),'Unknown');
assert.equal(result([x],[{...x,hash:undefined}]),'Unknown');
"""], cwd=ROOT, check=True)

    def test_invalid_binary_crc(self):
        data = zipped(zipfile.ZIP_STORED)
        self.assertIn('error', scan(data.replace(b'dummy', b'dumMy')))
