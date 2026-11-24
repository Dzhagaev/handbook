// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

/** @param {string} label */
const ru = (label) => ({ ru: label });

export default defineConfig({
  site: 'https://albertgreen.life',
  base: '/handbook',
  trailingSlash: 'ignore',
  // dist/ holds the built design tokens; the docs site builds to site/.
  outDir: './site',
  integrations: [
    starlight({
      title: { en: 'Albert Green Handbook', ru: 'Albert Green Handbook' },
      description: 'How Albert Green designs, builds, and runs data-intensive, security-critical systems: case studies, engineering standards, and the brand system.',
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
      customCss: ['./src/styles/fonts.css', './dist/tokens.css', './src/styles/brand.css', './src/styles/ag-shell.css', './src/styles/theme.css'],
      head: [
        { tag: 'meta', attrs: { name: 'theme-color', content: '#020604' } },
        { tag: 'meta', attrs: { name: 'author', content: 'Albert Green' } },
        { tag: 'meta', attrs: { property: 'og:image', content: 'https://albertgreen.life/handbook/assets/og.jpg' } },
        { tag: 'link', attrs: { rel: 'apple-touch-icon', href: '/handbook/assets/png/monogram-180.png' } },
      ],
      components: {
        ThemeProvider: './src/components/overrides/ThemeProvider.astro',
        SiteTitle: './src/components/overrides/SiteTitle.astro',
        Footer: './src/components/overrides/Footer.astro',
        Hero: './src/components/overrides/Hero.astro',
        SocialIcons: './src/components/overrides/SocialIcons.astro',
        Header: './src/components/overrides/Header.astro',
        ThemeSelect: './src/components/overrides/ThemeSelect.astro',
        LanguageSelect: './src/components/overrides/LanguageSelect.astro',
        MobileMenuFooter: './src/components/overrides/MobileMenuFooter.astro',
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
        {
          label: 'Overview',
          translations: ru('Обзор'),
          items: [
            { label: 'Start here', translations: ru('С чего начать'), link: '/' },
            { label: 'About', translations: ru('Обо мне'), slug: 'about' },
          ],
        },
        {
          label: 'Work',
          translations: ru('Проекты'),
          items: [
            { label: 'All work', translations: ru('Все проекты'), slug: 'work' },
            { label: 'РОСИНДАСТРИ', slug: 'work/rosindustry' },
            { label: 'iNCRYPTO', slug: 'work/incrypto' },
            { label: 'Phantom VPN', slug: 'work/phantom-vpn' },
            { label: 'Ghostmark', slug: 'work/ghostmark' },
            { label: 'phantom.guide', slug: 'work/phantom-guide' },
            { label: 'Private cloud', translations: ru('Частное облако'), slug: 'work/private-cloud' },
          ],
        },
        {
          label: 'Engineering',
          translations: ru('Инженерия'),
          items: [
            { label: 'Principles', translations: ru('Принципы'), slug: 'engineering' },
            { label: 'Data systems', translations: ru('Системы данных'), slug: 'engineering/data' },
            { label: 'Security baseline', translations: ru('Базовая безопасность'), slug: 'engineering/security' },
            { label: 'Running production', translations: ru('Эксплуатация'), slug: 'engineering/operations' },
            { label: 'How I use AI', translations: ru('Как я работаю с ИИ'), slug: 'engineering/ai' },
            { label: 'Stack', translations: ru('Стек'), slug: 'engineering/stack' },
          ],
        },
        { label: 'Work with me', translations: ru('Сотрудничество'), slug: 'work-with-me' },
        {
          label: 'Brand',
          translations: ru('Бренд'),
          collapsed: true,
          items: [
            { label: 'Brand overview', translations: ru('Обзор бренда'), slug: 'brand' },
            {
              label: 'Identity',
              translations: ru('Айдентика'),
              collapsed: true,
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
              collapsed: true,
              items: [
                { label: 'Tokens', translations: ru('Токены'), slug: 'brand/system/tokens' },
                { label: 'Spacing & layout', translations: ru('Отступы и сетка'), slug: 'brand/system/spacing' },
                { label: 'Radius & elevation', translations: ru('Радиусы и глубина'), slug: 'brand/system/elevation' },
                { label: 'Motion', translations: ru('Анимация'), slug: 'brand/system/motion' },
              ],
            },
            {
              label: 'Components',
              translations: ru('Компоненты'),
              collapsed: true,
              items: [
                { label: 'Button', translations: ru('Кнопка'), slug: 'brand/components/button' },
                { label: 'Eyebrow & section heading', translations: ru('Надзаголовок и заголовок секции'), slug: 'brand/components/eyebrow' },
                { label: 'Card & project card', translations: ru('Карточка и карточка проекта'), slug: 'brand/components/card' },
                { label: 'Stat', translations: ru('Показатель'), slug: 'brand/components/stat' },
                { label: 'Chip', translations: ru('Чип'), slug: 'brand/components/chip' },
                { label: 'Status pill', translations: ru('Статус'), slug: 'brand/components/status-pill' },
                { label: 'Language switch', translations: ru('Переключатель языка'), slug: 'brand/components/language-switch' },
                { label: 'Terminal block', translations: ru('Терминальный блок'), slug: 'brand/components/terminal' },
                { label: 'Form field', translations: ru('Поле формы'), slug: 'brand/components/form-field' },
                { label: 'Footer', translations: ru('Подвал'), slug: 'brand/components/footer' },
              ],
            },
            {
              label: 'Resources',
              translations: ru('Ресурсы'),
              collapsed: true,
              items: [
                { label: 'Accessibility', translations: ru('Доступность'), slug: 'brand/accessibility' },
                { label: 'Assets & downloads', translations: ru('Ассеты и загрузки'), slug: 'brand/assets' },
                { label: 'Brand changelog', translations: ru('История бренда'), slug: 'brand/changelog' },
              ],
            },
          ],
        },
        { label: 'Changelog', translations: ru('История изменений'), slug: 'changelog' },
      ],
    }),
  ],
});
