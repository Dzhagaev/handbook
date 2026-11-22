/** The full stack as listed on albertgreen.life. Groups only — no proficiency grades. */
export const stack = [
  { label: { en: 'Languages', ru: 'Языки' }, items: ['Python', 'Go', 'Rust', 'C', 'C++', 'TypeScript', 'JavaScript', 'SQL', 'Solidity', 'Bash'] },
  { label: { en: 'Backend', ru: 'Бэкенд' }, items: ['Django', 'FastAPI', 'asyncio', 'Celery', 'Node.js', 'gRPC', 'GraphQL', 'WebSockets', 'WebRTC · LiveKit', 'aiogram'] },
  { label: { en: 'Data', ru: 'Данные' }, items: ['PostgreSQL', 'Redis', 'ClickHouse', 'Elasticsearch', 'Kafka', 'RabbitMQ', 'PgBouncer', 'pgBackRest'] },
  { label: { en: 'Infrastructure', ru: 'Инфраструктура' }, items: ['Linux', 'Docker', 'Kubernetes', 'Terraform', 'Ansible', 'Traefik', 'Nginx', 'KVM / libvirt', 'Cloudflare', 'GitHub Actions'] },
  { label: { en: 'Observability', ru: 'Наблюдаемость' }, items: ['Prometheus', 'Grafana', 'Alertmanager', 'Loki', 'Sentry'] },
  { label: { en: 'Security', ru: 'Безопасность' }, items: ['WireGuard', 'OpenVPN', 'Xray · VLESS-Reality', 'Matrix · Synapse', 'E2EE', 'OIDC · OAuth 2.0', 'LUKS · Clevis', 'TLS · mTLS', 'nftables'] },
  { label: { en: 'Web3', ru: 'Web3' }, items: ['Ethereum', 'EVM', 'web3.py', 'TRON', 'Exchange APIs', 'Payments'] },
  { label: { en: 'Frontend', ru: 'Фронтенд' }, items: ['React', 'Next.js', 'Vue', 'Vite', 'Tailwind', 'GSAP'] },
  { label: { en: 'AI', ru: 'ИИ' }, items: ['LLM APIs', 'Agents', 'RAG', 'PyTorch'] },
] as const;
