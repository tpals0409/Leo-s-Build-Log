'use client';
import Link from 'next/link';
import { useEffect, useRef, useState } from 'react';
import type { PostCard as P } from '@/lib/db';
import { DICT, type Locale } from '@/lib/i18n';
import Thumb from './ui/Thumb';

const INTERVAL = 5000; // 사용자 지정 (2026-10-02)
const SWIPE = 40; // 이만큼(px) 가로로 끌면 다음/이전 글

// 대표 글(featured) 슬라이드: 영역 전체가 링크. 토스 기술 블로그 배치(사용자 지정 2026-12-02) — 넓은 화면은 왼쪽 제목·요약, 오른쪽 썸네일, 좁은 화면은 썸네일 아래 제목.
// 슬라이드를 한 칸에 겹쳐 쌓는다 → 넘어갈 때 화면이 흔들리지 않음.
// 마우스·키보드 포커스가 있으면 멈추고, 점·화살표를 누르거나 가로로 끌면(스와이프·드래그) 자동 넘김을 끈다. 움직임 줄이기 설정이면 자동으로 넘기지 않는다.
export default function FeaturedHero({ posts, locale }: { posts: P[]; locale: Locale }) {
  const [i, setI] = useState(0);
  const [held, setHeld] = useState(false);
  const [stopped, setStopped] = useState(false);
  const t = DICT[locale].home;
  const startX = useRef<number | null>(null);
  const swiped = useRef(false); // 끌어서 넘겼으면 손을 뗄 때의 링크 클릭은 무시
  // 겹쳐 쌓인 슬라이드는 전부 화면 안이라 lazy가 안 먹는다 → 지금 장과 다음 장 이미지만 받고, 넘어갈 때마다 다음 장을 미리 받는다
  const [loaded, setLoaded] = useState(() => new Set([0, 1]));
  useEffect(() => setLoaded((s) => (s.has(i) && s.has((i + 1) % posts.length) ? s : new Set([...s, i, (i + 1) % posts.length]))), [i, posts.length]);

  const go = (n: number) => (setI((n + posts.length) % posts.length), setStopped(true));

  useEffect(() => {
    if (posts.length < 2 || held || stopped || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const id = setInterval(() => setI((n) => (n + 1) % posts.length), INTERVAL);
    return () => clearInterval(id);
  }, [posts.length, held, stopped]);

  return (
    <section
      aria-roledescription="carousel"
      aria-label={t.featured}
      className="mb-10 mt-8"
      onMouseEnter={() => setHeld(true)}
      onMouseLeave={() => setHeld(false)}
      onFocus={() => setHeld(true)}
      onBlur={(e) => !e.currentTarget.contains(e.relatedTarget) && setHeld(false)}
    >
      <div
        className="relative grid touch-pan-y"
        onPointerDown={(e) => ((startX.current = e.clientX), (swiped.current = false))}
        onPointerUp={(e) => {
          const dx = startX.current === null ? 0 : e.clientX - startX.current;
          startX.current = null;
          if (posts.length > 1 && Math.abs(dx) > SWIPE) (swiped.current = true), go(dx < 0 ? i + 1 : i - 1);
        }}
        onPointerCancel={() => (startX.current = null)}
        onClickCapture={(e) => swiped.current && (e.preventDefault(), (swiped.current = false))}
        onDragStart={(e) => e.preventDefault()}
      >
        {posts.map((post, n) => (
          // fade는 바깥 div, press-card는 링크 — 한 요소에 transition 유틸리티가 둘이면 하나가 덮인다
          <div key={post.slug} inert={n !== i} data-on={n === i ? '' : undefined} className="slide-fade col-start-1 row-start-1">
            <Link href={`/${locale}/posts/${post.slug}`} className="group press-card grid items-center gap-5 lg:grid-cols-2 lg:gap-12">
              <div className="overflow-hidden rounded-panel lg:order-2">
                <Thumb src={loaded.has(n) ? post.thumbnail : null} eager={n === 0} sizes="(min-width: 1120px) 540px, 100vw" className="thumb-zoom aspect-3/2" />
              </div>
              <div className="lg:order-1">
                <h2 className="t-tile lg:mb-4 lg:t-section">{post.title}</h2>
                {post.summary && <p className="hidden t-body text-muted lg:block">{post.summary}</p>}
              </div>
            </Link>
          </div>
        ))}
      </div>
      {/* 좌우 꺾쇠(넓은 화면만, 원으로 감싸지 않음 — 사용자 지정 2026-10-02)와 점. 누르면 자동 넘김을 끈다 */}
      {posts.length > 1 && (
        <div className="mt-6 flex items-center justify-center lg:justify-start">
          <ArrowButton dir={-1} label={t.prev} onClick={() => go(i - 1)} />
          {posts.map((post, n) => (
            <button
              key={post.slug}
              type="button"
              aria-label={t.slide(n + 1)}
              aria-current={n === i}
              onClick={() => go(n)}
              className="press p-2"
            >
              <span className={`block size-2 rounded-pill ${n === i ? 'bg-primary' : 'bg-line'}`} />
            </button>
          ))}
          <ArrowButton dir={1} label={t.next} onClick={() => go(i + 1)} />
        </div>
      )}
    </section>
  );
}

function ArrowButton({ dir, label, onClick }: { dir: -1 | 1; label: string; onClick: () => void }) {
  return (
    <button type="button" aria-label={label} onClick={onClick} className="group hidden size-11 items-center justify-center text-fg lg:flex">
      <svg aria-hidden viewBox="0 0 24 24" className={`size-6 ${dir < 0 ? 'arrow-back' : 'arrow'}`} fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
        <path d={dir < 0 ? 'M15 6l-6 6 6 6' : 'M9 6l6 6-6 6'} />
      </svg>
    </button>
  );
}
