/** Shared header links — the same targets and icons as the top bar on albertgreen.life. */
export type Lang = 'en' | 'ru';

export const HOME = (lang: Lang) => `https://albertgreen.life/?lang=${lang}`;
export const BRIEF = (lang: Lang) => `https://start.albertgreen.life/?lang=${lang}`;

export const AVAILABLE = { en: 'Open to new projects', ru: 'Открыт к новым проектам' } as const;

/** Icon paths copied from the albertgreen.life sprite (24×24, stroke 1.8). */
export const SOCIAL = [
  { label: 'Email', href: 'mailto:info@albertgreen.life', ext: false,
    d: ['M3 7a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z', 'm3 7 9 6 9-6'] },
  { label: 'GitHub', href: 'https://github.com/Dzhagaev', ext: true,
    d: ['M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.4 5.4 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4', 'M9 18c-4.51 2-5-2-7-2'] },
  { label: 'Telegram', href: 'https://t.me/Rosindustry', ext: true,
    d: ['M21.5 3.5 2.5 11l6.2 2.3L11 20l3.4-4.1 4.6 3.6 2.5-16z', 'm8.7 13.3 8.8-6.3-6.5 8.9'] },
  { label: 'Instagram', href: 'https://www.instagram.com/albertgreen_life/', ext: true,
    d: ['M7.5 2.5h9a5 5 0 0 1 5 5v9a5 5 0 0 1-5 5h-9a5 5 0 0 1-5-5v-9a5 5 0 0 1 5-5z', 'M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0z', 'M17.5 6.5h.01'] },
  { label: 'Facebook', href: 'https://www.facebook.com/AlbertGreen.Life', ext: true,
    d: ['M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z'] },
] as const;
