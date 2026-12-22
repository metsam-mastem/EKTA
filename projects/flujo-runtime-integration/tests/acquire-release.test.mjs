import test from 'node:test';
import assert from 'node:assert/strict';
import { normalizeVersion, parseArgs, selectAsset } from '../scripts/acquire-release.mjs';

test('normalizes exact versions and rejects arbitrary refs', () => {
  assert.equal(normalizeVersion('3.51.3'), 'v3.51.3');
  assert.equal(normalizeVersion('v3.51.3'), 'v3.51.3');
  assert.throws(() => normalizeVersion('main'));
  assert.throws(() => normalizeVersion('../v3.51.3'));
});

test('parses explicit platform and output options', () => {
  assert.deepEqual(parseArgs(['--version', '3.51.3', '--platform', 'linux', '--arch', 'x64', '--format', 'deb', '--out', '/tmp/releases']), {
    version: '3.51.3', platform: 'linux', arch: 'x64', format: 'deb', out: '/tmp/releases'
  });
  assert.throws(() => parseArgs(['--unknown', 'x']));
  const bulk = parseArgs(['--all-versions', '--confirm-multi-gigabyte', '--platform', 'linux', '--arch', 'x64']);
  assert.equal(bulk.allVersions, true);
  assert.equal(bulk.confirmMultiGigabyte, true);
  assert.equal(bulk.format, 'appimage');
});

test('selects only the requested published platform asset with a digest', () => {
  const release = { tag_name: 'v3.51.3', assets: [
    { name: 'flujo-desktop-linux-x86_64.AppImage', digest: `sha256:${'a'.repeat(64)}`, browser_download_url: 'https://github.com/mario-andreschak/FLUJO/releases/download/v3.51.3/file' },
    { name: 'flujo-desktop-linux-amd64.deb', digest: `sha256:${'b'.repeat(64)}` }
  ] };
  assert.equal(selectAsset(release, { platform: 'linux', arch: 'x64', format: 'appimage' }).name, 'flujo-desktop-linux-x86_64.AppImage');
  assert.equal(selectAsset(release, { platform: 'linux', arch: 'x64', format: 'deb' }).name, 'flujo-desktop-linux-amd64.deb');
  assert.throws(() => selectAsset({ tag_name: 'v3.51.3', assets: [{ name: 'flujo-desktop-linux-x86_64.AppImage' }] }, { platform: 'linux', arch: 'x64', format: 'appimage' }), /no GitHub SHA-256 digest/);
  assert.throws(() => selectAsset(release, { platform: 'linux', arch: 'arm64', format: 'appimage' }), /unsupported platform/);
});
