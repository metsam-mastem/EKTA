#!/usr/bin/env node
import { createHash } from 'node:crypto';
import { createWriteStream } from 'node:fs';
import { access, mkdir, rename, rm, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { Transform } from 'node:stream';
import { Readable } from 'node:stream';
import { pipeline } from 'node:stream/promises';

const REPO = 'mario-andreschak/FLUJO';
const RELEASES_API = `https://api.github.com/repos/${REPO}/releases?per_page=100`;

export function normalizeVersion(value) {
  const match = String(value ?? '').replace(/^v/, '').match(/^(\d+)\.(\d+)\.(\d+)$/);
  if (!match) throw new Error('version must be latest or an exact semantic version such as 3.51.3');
  return `v${match[1]}.${match[2]}.${match[3]}`;
}

export function selectAsset(release, { platform, arch, format }) {
  const names = {
    win32: { x64: { exe: 'flujo-desktop-setup.exe', bootstrap: 'flujo-setup.exe' } },
    linux: { x64: { appimage: 'flujo-desktop-linux-x86_64.AppImage', deb: 'flujo-desktop-linux-amd64.deb' } },
    darwin: { arm64: { dmg: 'flujo-desktop-mac-arm64.dmg' }, x64: { dmg: 'flujo-desktop-mac-x64.dmg' } }
  };
  const expected = names[platform]?.[arch]?.[format];
  if (!expected) throw new Error(`unsupported platform/architecture/format: ${platform}/${arch}/${format}`);
  const asset = release.assets?.find(item => item.name === expected);
  if (!asset) throw new Error(`release ${release.tag_name} does not publish ${expected}`);
  if (!/^sha256:[a-f0-9]{64}$/i.test(asset.digest ?? '')) {
    throw new Error(`release asset ${expected} has no GitHub SHA-256 digest; refusing download`);
  }
  return asset;
}

export function parseArgs(argv) {
  const options = { version: 'latest', platform: process.platform, arch: process.arch, format: undefined, out: 'cache/flujo/releases', allVersions: false, confirmMultiGigabyte: false };
  for (let i = 0; i < argv.length; i++) {
    const key = argv[i];
    if (key === '--all-versions') { options.allVersions = true; continue; }
    if (key === '--confirm-multi-gigabyte') { options.confirmMultiGigabyte = true; continue; }
    if (!key.startsWith('--')) throw new Error(`unexpected argument: ${key}`);
    const value = argv[++i];
    if (!value || value.startsWith('--')) throw new Error(`missing value for ${key}`);
    const field = ({ '--version': 'version', '--platform': 'platform', '--arch': 'arch', '--format': 'format', '--out': 'out' })[key];
    if (!field) throw new Error(`unknown option: ${key}`);
    options[field] = value;
  }
  if (!options.format) options.format = options.platform === 'win32' ? 'exe' : options.platform === 'linux' ? 'appimage' : 'dmg';
  return options;
}

function assertSupportedNode() {
  const [major, minor, patch] = process.versions.node.split('.').map(Number);
  const supported = (major === 22 && (minor > 23 || (minor === 23 && patch >= 4))) ||
    (major === 24 && (minor > 22 || (minor === 22 && patch >= 1)));
  if (!supported) throw new Error(`FLUJO acquisition requires Node 22.23.4+ or 24.22.1+; current runtime is ${process.versions.node}`);
}

async function listReleases() {
  const response = await fetch(RELEASES_API, { headers: { accept: 'application/vnd.github+json', 'user-agent': 'EKTA-FLUJO-release-acquirer' } });
  if (!response.ok) throw new Error(`GitHub Releases API returned HTTP ${response.status}`);
  const releases = await response.json();
  if (!Array.isArray(releases)) throw new Error('GitHub Releases API response was not a release array');
  return releases.filter(item => !item.draft && !item.prerelease);
}

async function getRelease(version) {
  const releases = await listReleases();
  if (version === 'latest') return releases[0];
  const tag = normalizeVersion(version);
  return releases.find(item => item.tag_name === tag);
}

async function downloadVerified(asset, destination, tag) {
  const url = new URL(asset.browser_download_url);
  if (url.protocol !== 'https:' || url.hostname !== 'github.com') throw new Error('asset URL is not an official HTTPS GitHub release URL');
  const response = await fetch(url, { redirect: 'follow', headers: { 'user-agent': 'EKTA-FLUJO-release-acquirer' } });
  if (!response.ok || !response.body) throw new Error(`asset download failed with HTTP ${response.status}`);
  const finalHost = new URL(response.url).hostname;
  if (!['release-assets.githubusercontent.com', 'objects.githubusercontent.com', 'github.com'].includes(finalHost)) {
    throw new Error(`unexpected asset redirect host: ${finalHost}`);
  }

  const expected = asset.digest.slice('sha256:'.length).toLowerCase();
  const hash = createHash('sha256');
  let receivedBytes = 0;
  const meter = new Transform({
    transform(chunk, encoding, callback) {
      receivedBytes += chunk.length;
      hash.update(chunk);
      callback(null, chunk);
    }
  });
  const temporary = `${destination}.part-${process.pid}`;
  try {
    await pipeline(Readable.fromWeb(response.body), meter, createWriteStream(temporary, { flags: 'wx' }));
    const actual = hash.digest('hex');
    if (Number.isSafeInteger(asset.size) && receivedBytes !== asset.size) {
      throw new Error(`size mismatch: expected ${asset.size} bytes, received ${receivedBytes}`);
    }
    if (actual !== expected) throw new Error(`SHA-256 mismatch: expected ${expected}, received ${actual}`);
    await rename(temporary, destination);
    await writeFile(`${destination}.verified.json`, JSON.stringify({
      repository: REPO, tag,
      asset: asset.name, size: asset.size, sha256: actual, source_digest: asset.digest,
      verified_at: new Date().toISOString(), url: asset.browser_download_url
    }, null, 2) + '\n', { flag: 'wx' });
    return actual;
  } catch (error) {
    await rm(temporary, { force: true });
    throw error;
  }
}

async function downloadOne(release, asset, options) {
  const outputDir = path.resolve(options.out, release.tag_name, `${options.platform}-${options.arch}`);
  await mkdir(outputDir, { recursive: true });
  const destination = path.join(outputDir, asset.name);
  for (const candidate of [destination, `${destination}.verified.json`]) {
    try {
      await access(candidate);
      throw new Error(`refusing to overwrite existing artifact or receipt: ${candidate}; choose a new --out directory`);
    } catch (error) {
      if (error?.code !== 'ENOENT') throw error;
    }
  }
  const digest = await downloadVerified(asset, destination, release.tag_name);
  return { status: 'PASS', version: release.tag_name, asset: asset.name, destination, size: asset.size, sha256: digest };
}

async function main() {
  assertSupportedNode();
  const options = parseArgs(process.argv.slice(2));
  if (options.allVersions) {
    if (!options.confirmMultiGigabyte) throw new Error('--all-versions requires --confirm-multi-gigabyte; this may download many gigabytes');
    const releases = await listReleases();
    const plan = releases.map(release => {
      try { return { release, asset: selectAsset(release, options) }; }
      catch (error) { return { release, unavailable: error.message }; }
    });
    const ready = plan.filter(item => item.asset);
    const totalBytes = ready.reduce((sum, item) => sum + (Number(item.asset.size) || 0), 0);
    process.stdout.write(JSON.stringify({ status: 'PLAN', platform: options.platform, arch: options.arch, format: options.format, releases: releases.length, available_artifacts: ready.length, unavailable: plan.length - ready.length, estimated_bytes: totalBytes, estimated_gib: Number((totalBytes / (1024 ** 3)).toFixed(2)) }, null, 2) + '\\n');
    const results = [];
    for (const item of ready) {
      try { results.push(await downloadOne(item.release, item.asset, options)); }
      catch (error) { results.push({ status: 'BLOCKED', version: item.release.tag_name, asset: item.asset.name, error: error.message }); }
    }
    process.stdout.write(JSON.stringify({ status: results.every(item => item.status === 'PASS') ? 'PASS' : 'PARTIAL', results }, null, 2) + '\\n');
    if (results.some(item => item.status !== 'PASS')) process.exitCode = 2;
    return;
  }
  const release = await getRelease(options.version);
  if (!release) throw new Error(`release not found: ${options.version}`);
  const asset = selectAsset(release, options);
  const outputDir = path.resolve(options.out, release.tag_name, `${options.platform}-${options.arch}`);
  await mkdir(outputDir, { recursive: true });
  const destination = path.join(outputDir, asset.name);
  for (const candidate of [destination, `${destination}.verified.json`]) {
    try {
      await access(candidate);
      throw new Error(`refusing to overwrite existing artifact or receipt: ${candidate}; choose a new --out directory`);
    } catch (error) {
      if (error?.code !== 'ENOENT') throw error;
    }
  }
  const digest = await downloadVerified(asset, destination, release.tag_name);
  process.stdout.write(JSON.stringify({ status: 'PASS', version: release.tag_name, asset: asset.name, destination, sha256: digest }, null, 2) + '\n');
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  main().catch(error => {
    process.stderr.write(`BLOCKED: ${error.message}\n`);
    process.exitCode = 1;
  });
}
