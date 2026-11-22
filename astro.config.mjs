// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

/** @param {string} label */
const ru = (label) => ({ ru: label });

export default defineConfig({
  site: 'https://brand.albertgreen.life',
  trailingSlash: 'ignore',
  // dist/ holds the built design tokens; the docs site builds to site/.
  outDir: './site',
  integrations: [
    starlight({
      title: { en: 'Albert Green — Brand', ru: 'Albert Green — Бренд' },
      description: 'Brand guidelines and design system for Albert Green: logo, color, typography, voice, tokens and components.',
      favicon: '/favicon.svg',
      defaultLocale: 'root',
      locales: {
        root: { label: 'English', lang: 'en' },
        ru: { label: 'Русский', lang: 'ru' },
      },
      credits: false,
      lastUpdated: false,
      pagination: true,
      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
      customCss: ['./src/styles/fonts.css', './dist/tokens.css', './src/styles/brand.css', './src/styles/theme.css'],
      head: [
        { tag: 'meta', attrs: { name: 'theme-color', content: '#020409' } },
        { tag: 'meta', attrs: { name: 'author', content: 'Albert Green' } },
        { tag: 'meta', attrs: { property: 'og:image', content: 'https://brand.albertgreen.life/brand/og.jpg' } },
        { tag: 'link', attrs: { rel: 'apple-touch-icon', href: '/brand/png/monogram-180.png' } },
      ],
      components: {
        ThemeProvider: './src/components/overrides/ThemeProvider.astro',
        SiteTitle: './src/components/overrides/SiteTitle.astro',
        Footer: './src/components/overrides/Footer.astro',
        Hero: './src/components/docs/BrandHero.astro',
      },
      expressiveCode: {
        themes: ['github-dark-default', 'github-light-default'],
        styleOverrides: {
          borderRadius: '8px',
          borderColor: 'var(--ag-color-border-subtle)',
          codeFontFamily: 'var(--ag-font-family-mono)',
          uiFontFamily: 'var(--ag-font-family-mono)',
          codeFontSize: '0.84rem',
          frames: { shadowColor: 'transparent' },
        },
      },
      sidebar: [
        { label: 'Overview', translations: ru('Обзор'), link: '/' },
        {
          label: 'Brand',
          translations: ru('Бренд'),
          items: [
            { label: 'Logo', translations: ru('Логотип'), slug: 'brand/logo' },
            { label: 'Color', translations: ru('Цвет'), slug: 'brand/color' },
            { label: 'Typography', translations: ru('Типографика'), slug: 'brand/typography' },
            { label: 'Voice & tone', translations: ru('Голос и тон'), slug: 'brand/voice' },
            { label: 'Imagery & graphics', translations: ru('Изображения и графика'), slug: 'brand/imagery' },
            { label: 'Footer & attribution', translations: ru('Подвал и атрибуция'), slug: 'brand/attribution' },
          ],
        },
        {
          label: 'Design system',
          translations: ru('Дизайн-система'),
          items: [
            { label: 'Tokens', translations: ru('Токены'), slug: 'system/tokens' },
            { label: 'Spacing & layout', translations: ru('Отступы и сетка'), slug: 'system/spacing' },
            { label: 'Radius & elevation', translations: ru('Радиусы и глубина'), slug: 'system/elevation' },
            { label: 'Motion', translations: ru('Анимация'), slug: 'system/motion' },
          ],
        },
        {
          label: 'Components',
          translations: ru('Компоненты'),
          items: [
            { label: 'Button', translations: ru('Кнопка'), slug: 'components/button' },
            { label: 'Eyebrow & section heading', translations: ru('Надзаголовок и заголовок секции'), slug: 'components/eyebrow' },
            { label: 'Card & project card', translations: ru('Карточка и карточка проекта'), slug: 'components/card' },
            { label: 'Stat', translations: ru('Показатель'), slug: 'components/stat' },
            { label: 'Chip', translations: ru('Чип'), slug: 'components/chip' },
            { label: 'Status pill', translations: ru('Статус'), slug: 'components/status-pill' },
            { label: 'Language switch', translations: ru('Переключатель языка'), slug: 'components/language-switch' },
            { label: 'Terminal block', translations: ru('Терминальный блок'), slug: 'components/terminal' },
            { label: 'Form field', translations: ru('Поле формы'), slug: 'components/form-field' },
            { label: 'Footer', translations: ru('Подвал'), slug: 'components/footer' },
          ],
        },
        {
          label: 'Resources',
          translations: ru('Ресурсы'),
          items: [
            { label: 'Accessibility', translations: ru('Доступность'), slug: 'accessibility' },
            { label: 'Assets & downloads', translations: ru('Ассеты и загрузки'), slug: 'assets' },
            { label: 'Changelog', translations: ru('История изменений'), slug: 'changelog' },
          ],
        },
      ],
    }),
  ],
});
