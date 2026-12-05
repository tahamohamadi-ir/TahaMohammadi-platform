#!/usr/bin/env node
/**
 * Edge probe — does the public site actually load from this network?
 *
 * Fetches one or more pages, then every same-origin resource the page asks
 * a modern browser for (inline-free <link rel=stylesheet|preload|icon>,
 * <script src>, <img>, and the first <source> of each <picture>), with curl,
 * and reports per response: HTTP status, bytes received vs Content-Length,
 * time to first byte, total time and whether the transfer completed.
 *
 * Background (2026-11-09, REDESIGN-PLAN.fa.md §1): from Iran without a
 * proxy, responses larger than ~58 KB stalled and never completed. Run this
 * from the network you care about, with and without a VPN, and keep the
 * JSON output as evidence in Docs/10-tracking/.
 *
 * Usage:
 *   node scripts/edge-probe.mjs [--base https://tahamohamadi.ir] [--direct]
 *        [--timeout 30] [--json out.json] [/ /en/ /fa/ ...]
 *
 *   --direct   bypass any HTTP(S)_PROXY / system proxy (curl --noproxy '*')
 */
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import os from 'node:os'
import path from 'node:path'

const args = process.argv.slice(2)
const opt = (name, fallback) => {
  const i = args.indexOf(name)
  if (i === -1) return fallback
  const [value] = args.splice(i, 2).slice(1)
  return value
}
const flag = (name) => {
  const i = args.indexOf(name)
  if (i === -1) return false
  args.splice(i, 1)
  return true
}

const base = opt('--base', 'https://tahamohamadi.ir').replace(/\/+$/, '')
const timeout = Number(opt('--timeout', '30'))
const jsonOut = opt('--json', null)
const direct = flag('--direct')
const pages = args.length ? args : ['/', '/en/', '/fa/']

const tmp = mkdtempSync(path.join(os.tmpdir(), 'edge-probe-'))
const body = path.join(tmp, 'body.bin')

function curl(url) {
  const format = JSON.stringify({
    code: '%{http_code}',
    size: '%{size_download}',
    length: '%header{content-length}',
    ttfb: '%{time_starttransfer}',
    total: '%{time_total}',
    exit: '%{exitcode}',
    ip: '%{remote_ip}',
    proto: '%{http_version}',
    cache: '%header{cf-cache-status}',
  })
  const cmd = ['-s', '-o', body, '--max-time', String(timeout), '--compressed']
  if (direct) cmd.push('--noproxy', '*')
  cmd.push('-w', format, url)
  let raw
  try {
    raw = execFileSync('curl', cmd, { encoding: 'utf8' })
  } catch (error) {
    // curl exits non-zero on timeout but still prints the -w line.
    raw = error.stdout ?? '{}'
  }
  const r = JSON.parse(raw || '{}')
  const size = Number(r.size || 0)
  const length = r.length ? Number(r.length) : null
  return {
    url,
    code: Number(r.code || 0),
    bytes: size,
    contentLength: length,
    ttfb: Number(r.ttfb || 0),
    total: Number(r.total || 0),
    curlExit: Number(r.exit || 0),
    complete:
      Number(r.exit || 0) === 0 &&
      Number(r.code) >= 200 &&
      Number(r.code) < 400 &&
      (length === null || size >= length),
    ip: r.ip,
    proto: r.proto,
    cache: r.cache || null,
  }
}

function references(html) {
  const refs = new Set()
  const add = (url) => {
    if (!url || /^(?:[a-z]+:|\/\/|#|data:)/i.test(url)) return
    refs.add(url.split('#')[0])
  }
  const flat = html.replace(
    /<picture\b[^>]*>([\s\S]*?)<\/picture>/gi,
    (_, inner) => inner.match(/<source\b[^>]*>/i)?.[0] ?? '',
  )
  for (const tag of flat.match(/<(?:link|script|img|source)\b[^>]*>/gi) ??
    []) {
    if (/^<link\b/i.test(tag)) {
      const rel = tag.match(/\brel="([^"]*)"/i)?.[1] ?? ''
      if (!/\b(?:stylesheet|preload|modulepreload|icon)\b/i.test(rel)) continue
      add(tag.match(/\bhref="([^"]*)"/i)?.[1])
      continue
    }
    add(tag.match(/\bsrc="([^"]*)"/i)?.[1])
    const srcset = tag.match(/\bsrcset="([^"]*)"/i)?.[1]
    // A browser picks one candidate; probe the largest, the worst case.
    if (srcset) add(srcset.split(',').at(-1).trim().split(/\s+/)[0])
  }
  return [...refs]
}

const kb = (n) => `${(n / 1024).toFixed(1)}KB`.padStart(9)
const report = {
  base,
  direct,
  startedAt: new Date().toISOString(),
  pages: [],
}

for (const page of pages) {
  const doc = curl(base + page)
  const html = doc.complete ? readFileSync(body, 'utf8') : ''
  const resources = references(html).map((ref) =>
    curl(new URL(ref, base + page).toString()),
  )
  report.pages.push({ page, document: doc, resources })
  const all = [doc, ...resources]
  const failed = all.filter((r) => !r.complete).length
  console.log(
    `\n${page}  ${failed ? `FAIL ${failed}/${all.length}` : `OK ${all.length}`}` +
      `  (path: ${direct ? 'direct' : 'system proxy'})`,
  )
  for (const r of all) {
    const label = r.url.replace(base, '')
    const sizes = r.contentLength
      ? `${kb(r.bytes)}/${kb(r.contentLength).trim()}`
      : kb(r.bytes)
    console.log(
      `  ${r.complete ? 'ok  ' : 'FAIL'} ${String(r.code).padStart(3)} ${sizes}` +
        `  ttfb ${r.ttfb.toFixed(2)}s  total ${r.total.toFixed(2)}s  ${label}`,
    )
  }
}

rmSync(tmp, { recursive: true, force: true })
if (jsonOut) writeFileSync(jsonOut, JSON.stringify(report, null, 2) + '\n')
const anyFailed = report.pages.some(
  (p) => !p.document.complete || p.resources.some((r) => !r.complete),
)
process.exit(anyFailed ? 1 : 0)
