// Packs the lessons listed in data/index.json into one data/lessons.json, so the site loads them in a single request.
import { readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

const dir = process.argv[2] ?? 'dist/data';

async function bundle(folder, label) {
  const index = JSON.parse(await readFile(join(folder, 'index.json'), 'utf8'));
  const lessons = await Promise.all(
    index.lessons.map(async (file) => JSON.parse(await readFile(join(folder, file), 'utf8'))),
  );
  await writeFile(join(folder, 'lessons.json'), JSON.stringify({ lessons }));
  console.log(`Bundled ${lessons.length} ${label} lessons into ${join(folder, 'lessons.json')}`);
}

await bundle(dir, 'Murphy');
await bundle(join(dir, 'p32'), 'Polyglot 32');
