// Exercise the exact guide example with synthetic in-memory file APIs only.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import crypto from 'node:crypto';
import vm from 'node:vm';

const guide = readFileSync(new URL('../../final-reproduction-guide.md', import.meta.url), 'utf8');
const examples = [...guide.matchAll(/^@'\r?\n([\s\S]*?)\r?\n'@ \| node(?: --env-file=\.env)?\r?$/gm)];
assert.equal(examples.length, 2, 'Expected environment and Compose seed examples');
const example = examples.find(([, code]) => code.includes("fs.writeFileSync('.env'"))?.[1];
assert(example, 'Missing exact environment example');

function execute(code) {
  let output;
  let writes = 0;
  const fakeFs = {
    readFileSync(file, encoding) {
      assert.equal(file, '.local/pr3-reproduction/db-password.txt');
      assert.equal(encoding, 'utf8');
      return 'synthetic-password\n';
    },
    writeFileSync(file, content, options) {
      assert.equal(file, '.env');
      assert.equal(options.flag, 'wx', 'Must refuse to overwrite existing configuration');
      output = content;
      writes++;
    },
  };
  vm.runInNewContext(code, {require(name) {
    if (name === 'node:fs') return fakeFs;
    if (name === 'node:crypto') return crypto;
    throw new Error('Unexpected module: ' + name);
  }}, {timeout: 1000});
  assert.equal(writes, 1);
  const lines = output.trimEnd().split('\n');
  assert.equal(lines.length, 8, 'Environment example must emit eight separate entries');
  const entries = Object.fromEntries(lines.map(line => {
    assert.match(line, /^[A-Z_]+=[^\r\n]+$/);
    const split = line.indexOf('=');
    return [line.slice(0, split), line.slice(split + 1)];
  }));
  assert.equal(Object.keys(entries).length, 8);
  for (const [key, db] of [['DATABASE_URL', 'pr3_reproduction_dev'], ['TEST_DATABASE_URL', 'pr3_reproduction_test']]) {
    const url = new URL(entries[key]);
    assert.equal(url.hostname, '127.0.0.1');
    assert.equal(url.port, '55473');
    assert.equal(url.username, 'repro_local');
    assert.equal(url.password, 'synthetic-password');
    assert.equal(url.pathname, '/' + db);
  }
  assert.match(entries.SESSION_SECRET, /^[a-f0-9]{96}$/);
  for (const key of ['DEMO_PASSWORD', 'POSTGRES_PASSWORD']) assert.match(entries[key], /^[a-f0-9]{48}$/);
  assert.equal(entries.PORT, '3173');
  assert.equal(entries.NODE_ENV, 'development');
  assert.equal(entries.REGISTRATION_LIFECYCLE_WRITES_ENABLED, 'true');
}

execute(example);
const broken = example.replace(".join('\\n')", ".join('\\\\n')");
assert.notEqual(broken, example, 'Regression control must change the example');
assert.throws(() => execute(broken), /eight separate entries/);
console.log(JSON.stringify({result: 'PASS', environmentEntries: 8, exactGuideExample: true,
  rejectsLiteralBackslashSeparator: true, realFilesWritten: 0}));
