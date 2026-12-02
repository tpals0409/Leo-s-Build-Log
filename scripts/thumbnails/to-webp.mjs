// 글 썸네일 SVG → content/posts/<slug>/thumbnail.webp (1536x1024). 저장소 루트에서 실행.
//   python3 draw_1.py · draw_2.py · draw_samples.py  (scripts/thumbnails 안에서, thumbs-svg/<slug>.svg 생성)
//   node scripts/thumbnails/to-webp.mjs
// 새 글은 draw_*.py에 장면 함수를 추가하고 같은 순서로 돌린다. 화풍: AGENTS.md '썸네일'.
import sharp from 'sharp';
import { readdirSync, statSync } from 'node:fs';
const dir = 'scripts/thumbnails/thumbs-svg';
for (const f of readdirSync(dir).filter((f) => f.endsWith('.svg'))) {
  const slug = f.slice(0, -4);
  const out = `content/posts/${slug}/thumbnail.webp`;
  await sharp(`${dir}/${f}`, { density: 72 }).resize(1536, 1024).webp({ quality: 88 }).toFile(out);
  console.log(slug, statSync(out).size);
}
