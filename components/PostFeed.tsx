import Link from 'next/link';
import type { PostCard as P } from '@/lib/db';
import { DICT, fmtDate, type Locale } from '@/lib/i18n';
import { PROJECTS } from '@/lib/projects';
import ClampTitle from './ui/ClampTitle';
import Thumb from './ui/Thumb';

const CHIP = 'rounded-pill bg-fog px-2 py-1 t-caption';

// 홈 글 목록(토스 기술 블로그 배치, 사용자 지정 2026-12-02): 왼쪽 분류·프로젝트 칩 / 제목 / 요약 / 날짜, 오른쪽 작은 썸네일.
export default function PostFeed({ posts, locale }: { posts: P[]; locale: Locale }) {
  const t = DICT[locale];
  return (
    <ul className="max-w-3xl">
      {posts.map((post) => {
        const project = PROJECTS.find((p) => p.slug === post.project);
        return (
          <li key={post.id}>
            <Link href={`/${locale}/posts/${post.slug}`} className="group press-card flex items-center gap-8 py-7">
              <span className="flex min-w-0 flex-1 flex-col gap-2">
                <span className="flex gap-1.5">
                  <span className={`${CHIP} text-label`}>{t.category[post.category]}</span>
                  {project && <span className={`${CHIP} text-muted`}>{project.name[locale]}</span>}
                </span>
                <ClampTitle title={post.title} className="t-body sm:t-tile" />
                <span className="line-clamp-2 t-body-sm text-muted">{post.summary}</span>
                <time dateTime={post.created_at.toISOString()} className="t-caption text-muted">{fmtDate(post.created_at, locale)}</time>
              </span>
              <span className="w-28 shrink-0 overflow-hidden rounded-card sm:w-48">
                <Thumb src={post.thumbnail} sizes="(min-width: 640px) 192px, 112px" className="thumb-zoom aspect-3/2" />
              </span>
            </Link>
          </li>
        );
      })}
    </ul>
  );
}
