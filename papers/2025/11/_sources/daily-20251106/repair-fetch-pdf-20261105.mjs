import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const root = path.dirname(fileURLToPath(import.meta.url));
for (const id of ['2511.02627', '2511.02589', '2511.02605']) {
  const name = 'repair-pdf-' + id + 'v1';
  const receiptPath = path.join(root, name + '.request.json');
  if (fs.existsSync(receiptPath)) continue;
  const url = 'https://arxiv.org/pdf/' + id + 'v1';
  const receipt = { url, method: 'GET', checked: new Date().toISOString() };
  try {
    const response = await fetch(url, { signal: AbortSignal.timeout(30000) });
    const bytes = Buffer.from(await response.arrayBuffer());
    const isPdf = bytes.subarray(0, 5).toString() === '%PDF-';
    Object.assign(receipt, { status: response.status, finalUrl: response.url,
      bytes: bytes.length, contentType: response.headers.get('content-type'),
      isPdf, sha256: crypto.createHash('sha256').update(bytes).digest('hex') });
    fs.writeFileSync(path.join(root, name + (isPdf ? '.pdf' : '.raw')), bytes, { flag: 'wx' });
  } catch (error) {
    receipt.error = String(error);
  }
  fs.writeFileSync(receiptPath, JSON.stringify(receipt, null, 2), { flag: 'wx' });
  console.log(name, JSON.stringify(receipt));
}
