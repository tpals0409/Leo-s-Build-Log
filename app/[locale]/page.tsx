import FeaturedHero from '@/components/FeaturedHero';
import Link from 'next/link';
import PostFeed from '@/components/PostFeed';
import ProjectGrid from '@/components/ProjectGrid';
import Container from '@/components/ui/Container';
import SectionHeader from '@/components/ui/SectionHeader';
import { getHome } from '@/lib/db';
import { CATEGORIES, DICT } from '@/lib/i18n';
import { localeOf } from '@/lib/page';
import { PROJECTS } from '@/lib/projects';
import { SITE } from '@/lib/site';

export const dynamic = 'force-dynamic';

const TAB = 'tap press inline-flex h-9 items-center justify-center rounded-pill bg-fog px-[15px] t-body-sm aria-[current=page]:bg-fg aria-[current=page]:text-surface';

// 대표 글 슬라이드(최대 5) → 분류 탭 + 글 10편 목록 → 프로젝트 4 (AGENTS.md 정보 구조, 토스식 목록은 사용자 지정 2026-12-02)
export default async function Home({ params, searchParams }: { params: Promise<{ locale: string }>; searchParams: Promise<{ category?: string }> }) {
  const locale = await localeOf(params);
  const t = DICT[locale].home;
  const sp = await searchParams;
  const category = (CATEGORIES as readonly string[]).includes(sp.category ?? '') ? sp.category! : '';
  const { featured, latest } = await getHome(locale, category);
  const tabs = [{ key: '', label: DICT[locale].posts.all }, ...CATEGORIES.map((c) => ({ key: c, label: DICT[locale].category[c] }))];

  return (
    <Container className="pb-20">
      <h1 className="sr-only">{SITE.name[locale]}</h1>
      {featured.length > 0 && <FeaturedHero posts={featured} locale={locale} />}

      <section className={featured.length ? '' : 'pt-12'}>
        <SectionHeader title={t.latest} href={`/${locale}/posts${category ? `?category=${category}` : ''}`} linkLabel={t.all} />
        <nav className="mb-2 flex flex-wrap gap-2">
          {tabs.map((tab) => (
            <Link key={tab.key} href={`/${locale}${tab.key ? `?category=${tab.key}` : ''}`} scroll={false}
              aria-current={tab.key === category ? 'page' : undefined} className={TAB}>
              {tab.label}
            </Link>
          ))}
        </nav>
        {latest.length ? <PostFeed posts={latest} locale={locale} /> : <p className="py-12 text-muted">{t.empty}</p>}
      </section>

      <section className="mt-10 border-t border-line pt-10">
        <SectionHeader title={t.projects} href={`/${locale}/projects`} linkLabel={t.all} />
        <ProjectGrid projects={PROJECTS.slice(0, 4)} locale={locale} />
      </section>
    </Container>
  );
}
