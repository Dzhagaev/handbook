/**
 * Case studies: the single source for the work index, the home grid, and each case header.
 * Facts only — every line here must match what is live on albertgreen.life.
 */
export type CaseId = 'rosindustry' | 'incrypto' | 'phantom-vpn' | 'ghostmark' | 'phantom-guide' | 'private-cloud';
type L = { en: string; ru: string };

export interface Case {
  id: CaseId;
  name: string;
  /** Public domain, shown and linked as-is. */
  domain?: string;
  tags: { en: string[]; ru: string[] };
  line: L;
  role: L;
  /** When the product started, shown in the case summary. */
  since: L;
  stack: string[];
  /** Screenshot in public/assets/work/ (without extension). Omitted → brand card. */
  shot?: string;
  alt?: L;
  /** Short label for the brand card when there is no screenshot. */
  mark?: string;
  /** Status when it is not simply "live in production" (e.g. part of the product in pre-launch). */
  status?: L;
}

const founder: L = { en: 'Founder · architect · lead developer', ru: 'Основатель · архитектор · ведущий разработчик' };
export const status: L = { en: 'Live in production', ru: 'Работает в продакшене' };

export const cases: Case[] = [
  {
    id: 'rosindustry',
    name: 'РОСИНДАСТРИ',
    domain: 'rosindustry.pro',
    tags: { en: ['B2B', 'High traffic', 'Data pipelines'], ru: ['B2B', 'Высокая нагрузка', 'Конвейеры данных'] },
    line: {
      en: 'Nationwide B2B platform for Russian industry, kept in sync daily with the entire government business registry.',
      ru: 'Общенациональная B2B-платформа для промышленности России с ежедневной синхронизацией всего госреестра.',
    },
    since: { en: 'May 2025 · in active development', ru: 'Май 2025 · в активной разработке' },
    role: founder,
    stack: ['Python', 'Django', 'PostgreSQL', 'PgBouncer', 'Celery', 'Redis', 'Docker', 'Traefik', 'Cloudflare', 'Prometheus'],
    shot: 'rosindustry',
    alt: { en: 'РОСИНДАСТРИ home page: the industrial portal hero with sign-up call to action', ru: 'Главная РОСИНДАСТРИ: промышленный портал с призывом зарегистрировать компанию' },
  },
  {
    id: 'incrypto',
    name: 'iNCRYPTO',
    domain: 'incrypto.me',
    tags: { en: ['Fintech', 'Crypto', 'Own nodes'], ru: ['Финтех', 'Крипто', 'Свои ноды'] },
    line: {
      en: 'Exchange, payments and wallets under one account, on our own blockchain nodes. Wallet live; exchange and payments in pre-launch.',
      ru: 'Обмен, платежи и кошельки в одном аккаунте, на собственных блокчейн-нодах. Кошелёк работает; обменник и платежи — в пре-лонче.',
    },
    since: { en: '2026', ru: '2026' },
    role: founder,
    stack: ['Python', 'FastAPI', 'SQLAlchemy', 'PostgreSQL', 'Redis', 'web3', 'aiogram', 'Vite'],
    shot: 'incrypto-2611',
    status: { en: 'Wallet live · exchange in pre-launch', ru: 'Кошелёк работает · обменник в пре-лонче' },
    alt: { en: 'iNCRYPTO home page: exchange, payments and wallets under one account, with the networks table', ru: 'Главная iNCRYPTO: обмен, платежи и кошельки в одном аккаунте, таблица сетей' },
  },
  {
    id: 'phantom-vpn',
    name: 'Phantom VPN',
    domain: 'phantom.top',
    tags: { en: ['Privacy', 'Networking', 'Telegram'], ru: ['Приватность', 'Сети', 'Telegram'] },
    line: {
      en: 'No-logs VPN bought, configured, and managed entirely inside Telegram. Three protocols in every subscription.',
      ru: 'VPN без логов, который покупают, настраивают и ведут прямо в Telegram. Три протокола в каждой подписке.',
    },
    since: { en: '2026', ru: '2026' },
    role: founder,
    stack: ['Python', 'FastAPI', 'SQLAlchemy', 'Redis', 'aiogram', 'OpenVPN', 'Xray (VLESS-Reality)'],
    shot: 'phantom',
    alt: { en: 'Phantom VPN landing page: zero-logs headline and the Open in Telegram button', ru: 'Лендинг Phantom VPN: заголовок про отсутствие логов и кнопка «Открыть в Telegram»' },
  },
  {
    id: 'ghostmark',
    name: 'Ghostmark',
    domain: 'ghostmark.pro',
    tags: { en: ['Real-time', 'SaaS', 'Monitoring'], ru: ['Real-time', 'SaaS', 'Мониторинг'] },
    line: {
      en: 'Captures every YouTube and Twitch comment the moment it appears — with timestamps and full text, even after it’s deleted.',
      ru: 'Фиксирует каждый комментарий YouTube и Twitch в момент появления — с таймстемпом и полным текстом, даже если его удалят.',
    },
    since: { en: '2026', ru: '2026' },
    role: founder,
    stack: ['Python', 'FastAPI', 'asyncpg', 'PostgreSQL', 'Redis', 'aiogram', 'Vite'],
    shot: 'ghostmark',
    alt: { en: 'Ghostmark landing page: a live comment feed with a captured comment highlighted', ru: 'Лендинг Ghostmark: лента комментариев с отмеченным захваченным комментарием' },
  },
  {
    id: 'phantom-guide',
    name: 'phantom.guide',
    domain: 'phantom.guide',
    tags: { en: ['Privacy', 'Messaging', 'E2EE'], ru: ['Приватность', 'Мессенджер', 'E2EE'] },
    line: {
      en: 'Privacy-first messenger on the open Matrix protocol. No phone number, no email — and every chat end-to-end encrypted by default.',
      ru: 'Приватный мессенджер на открытом протоколе Matrix. Без номера телефона и почты — и с E2EE во всех чатах по умолчанию.',
    },
    since: { en: '2026', ru: '2026' },
    role: founder,
    stack: ['Matrix', 'Synapse', 'MAS', 'Element', 'LiveKit', 'PostgreSQL', 'Vite'],
    mark: 'E2EE · Matrix',
  },
  {
    id: 'private-cloud',
    name: 'Private cloud',
    tags: { en: ['Infrastructure', 'SRE', 'Security'], ru: ['Инфраструктура', 'SRE', 'Безопасность'] },
    line: {
      en: 'The infrastructure every product above runs on — designed, built, and operated solo across several servers.',
      ru: 'Инфраструктура, на которой работают все продукты выше: спроектирована, построена и эксплуатируется мной в одиночку на нескольких серверах.',
    },
    since: { en: '2026', ru: '2026' },
    role: { en: 'Architect · sole operator', ru: 'Архитектор · единственный оператор' },
    stack: ['Linux', 'nftables', 'Docker', 'KVM', 'Traefik', 'Cloudflare', 'PostgreSQL', 'pgBackRest', 'Prometheus', 'Alertmanager', 'LUKS'],
    mark: 'Infra · SRE',
  },
];

export const caseName = (c: Case, lang: 'en' | 'ru') => (c.id === 'private-cloud' && lang === 'ru' ? 'Частное облако' : c.name);
export const getCase = (id: CaseId) => cases.find((c) => c.id === id)!;
