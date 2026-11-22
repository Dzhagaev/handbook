import type { AstroGlobal } from 'astro';
export type Lang = 'en' | 'ru';
export const langOf = (astro: AstroGlobal): Lang => (astro.locals.starlightRoute?.lang === 'ru' ? 'ru' : 'en');
export const pick = <T,>(lang: Lang, en: T, ru: T) => (lang === 'ru' ? ru : en);
