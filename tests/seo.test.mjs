import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';

// Runs the SEO audit on the generated pages. Fails on bad titles, descriptions, H1s, canonicals,
// broken internal links, invalid structured data and sitemap problems.
test('SEO audit passes on every public page', () => {
  const r = spawnSync('python3', ['scripts/seo_audit.py'], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stdout + r.stderr);
});
