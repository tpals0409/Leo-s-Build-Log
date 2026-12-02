import type { Post } from '@/lib/db';
import { DICT, type Locale } from '@/lib/i18n';
import { SITE_URL } from '@/lib/site';

// 본문은 Shadow DOM(<template shadowrootmode>) 안에 있어서 HTML을 글자로만 읽는 도구는 제목만 본다.
// 그런 도구도 글을 읽도록 BlogPosting에 본문 텍스트(plain_text)를 함께 싣는다.
// '<'를 <로 바꿔야 본문에 </script>가 있어도 스크립트가 끝나지 않는다 (Next 문서 guides/json-ld).
export default function PostJsonLd({ post, locale }: { post: Post; locale: Locale }) {
  const url = `${SITE_URL}/${locale}/posts/${post.slug}`;
  const data = {
    '@context': 'https://schema.org',
    '@type': 'BlogPosting',
    headline: post.title,
    description: post.summary || undefined,
    articleBody: post.plain_text,
    inLanguage: locale,
    datePublished: post.created_at.toISOString(),
    dateModified: post.updated_at.toISOString(),
    url,
    mainEntityOfPage: url,
    image: post.thumbnail ? new URL(post.thumbnail, SITE_URL).href : undefined,
    keywords: post.tags.length ? post.tags.join(', ') : undefined,
    author: { '@type': 'Person', name: DICT[locale].about.realName, url: `${SITE_URL}/${locale}/about` },
  };
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(data).replace(/</g, '\\u003c') }} />;
}
