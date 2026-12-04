// Exercise the exact guide example with synthetic in-memory file APIs only.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import crypto from 'node:crypto';
import vm from 'node:vm';

const guide = readFileSync(new URL('../../final-reproduction-guide.md', import.meta.url), 'utf8').replaceAll('\r\n', '\n');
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

const composeExample = examples.find(([, code]) => code.includes("execFileSync('docker'"))?.[1];
assert(composeExample, 'Missing exact Compose seed example');
function executeCompose(code) {
  const password = 'synthetic-in-memory-demo-password';
  // Host environment deliberately remains production: only the explicit -e
  // argument may select development inside the one-off container.
  const env = Object.freeze({NODE_ENV: 'production', DEMO_PASSWORD: password});
  const output = [];
  let calls = 0;
  const fakeChildProcess = {execFileSync(command, args, options) {
    calls++;
    assert.equal(command, 'docker');
    assert(args.some((arg, i) => arg === '-e' && args[i + 1] === 'NODE_ENV=development'),
      'Explicit local NODE_ENV override required');
    assert(!args.some(arg => arg.includes(password)), 'Password must not appear in arguments');
    assert.deepEqual(Array.from(args), ['compose', '-p', 'gather-pr3-repro', '--env-file', '.env',
      'run', '--rm', '--no-deps', '-T', '-e', 'NODE_ENV=development', '-e', 'DEMO_PASSWORD',
      'migrate', 'node', 'dist/server/seed.js']);
    assert.equal(options.env, env, 'Pass synthetic DEMO_PASSWORD via environment');
    assert.equal(options.stdio, 'inherit');
    assert.equal(options.timeout, 120000);
  }};
  vm.runInNewContext(code, {process: {env}, console: {
    log: (...args) => output.push(args.join(' ')),
    error: (...args) => output.push(args.join(' ')),
  }, require(name) {
    assert.equal(name, 'node:child_process', 'Only fake child_process is available');
    return fakeChildProcess;
  }}, {timeout: 1000});
  assert.equal(calls, 1);
  assert(!output.join('\n').includes(password), 'Password must not appear in output');
  assert.equal(output.length, 0, 'Compose example must not print configuration');
}
executeCompose(composeExample);
const missingOverride = composeExample.replace("'-e','NODE_ENV=development',", '');
assert.notEqual(missingOverride, composeExample);
assert.throws(() => executeCompose(missingOverride), /Explicit local NODE_ENV override required/);
const leakedPassword = composeExample.replace("'-e','DEMO_PASSWORD'", "'-e','DEMO_PASSWORD='+process.env.DEMO_PASSWORD");
assert.notEqual(leakedPassword, composeExample);
assert.throws(() => executeCompose(leakedPassword), /Password must not appear in arguments/);
const sha = value => crypto.createHash('sha256').update(value).digest('hex');
console.log(JSON.stringify({result: 'PASS', environmentEntries: 8, exactGuideExample: true,
  rejectsLiteralBackslashSeparator: true, exactComposeExample: true,
  rejectsMissingComposeNodeEnv: true, rejectsPasswordArgument: true,
  composeCallsMocked: 1, realChildProcesses: 0, realFilesWritten: 0,
  guideSha256: sha(guide), checkerSha256: sha(readFileSync(new URL(import.meta.url), 'utf8').replaceAll('\r\n', '\n'))}));
