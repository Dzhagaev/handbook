/**
 * Prefix a root-relative path with the site base (`/handbook`).
 * Use it for every hand-written href/src in components; Starlight handles its own links.
 */
const BASE = import.meta.env.BASE_URL.replace(/\/$/, '');
export const withBase = (path: string) => (path.startsWith('/') ? BASE + path : path);
/** Locale-aware page link: `page('/work/', 'ru')` → `/handbook/ru/work/`. */
export const page = (path: string, lang: 'en' | 'ru' = 'en') => withBase((lang === 'ru' ? '/ru' : '') + path);
