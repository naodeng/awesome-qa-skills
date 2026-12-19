import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
const run = promisify(execFile);
const cwd = process.argv[2];
if (!cwd) throw new Error('Usage: node reproduce_sparse_buffer.mjs <repository checkout>');
const args = ['--literal-pathspecs', 'ls-tree', '-r', '-z', 'HEAD', '--', 'skills', 'skills/en', 'skills/en/testing-types', 'skills/en/testing-types/functional-testing'];
try {
  const { stdout } = await run('git', args, { cwd, encoding: 'utf8' });
  console.log({ defaultBuffer: 'PASS', bytes: Buffer.byteLength(stdout) });
} catch (error) {
  console.log({ defaultBuffer: 'FAIL', code: error.code, message: error.message, bufferedBytes: Buffer.byteLength(error.stdout || '') });
}
const { stdout } = await run('git', args, { cwd, encoding: 'utf8', maxBuffer: 4 * 1024 * 1024 });
console.log({ bytes: Buffer.byteLength(stdout), symlinkEntries: stdout.split('\0').filter(x => x.startsWith('120000 ')).length });
