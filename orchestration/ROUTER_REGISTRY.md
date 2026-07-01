# Router Registry
# Последнее обновление: 2026-07-01 (Claude 5 family: +sonnet-agent)
# НЕ читать автоматически каждую сессию — только при роутинге.

---

## EXECUTORS (основные исполнители)

### Полная матрица моделей (7 уровней - Claude 5 family)

| # | name | model_id | provider | cost | latency | context | best_for | avoid_for |
|---|------|----------|----------|------|---------|---------|---------|-----------|
| 1 | `gemini-worker` | gemini-2.5-pro | Google | $low | ~1s | 1M tokens | суммаризация, извлечение, черновики, перевод, анализ логов, широкий контекст, первые драфты | задачи требующие Claude reasoning, точная стилистика RU |
| 2 | `haiku-worker` | claude-haiku-4-5 | Anthropic | $low | ~0.5s | 200k | классификация, тегирование, простая маршрутизация, валидация формата, короткие трансформации, парсинг | сложное рассуждение, креатив, длинные тексты |
| 3 | `openai-worker` | gpt-5.3-codex | OpenAI | $low-med | ~1-2s | 128k | фокусный кодинг, рефакторинг, патчи, тесты, code review | архитектурные решения, security, русский контент |
| 4 | `sonnet-engineer` | claude-sonnet-4-6 | Anthropic | $medium | ~2-3s | 200k | быстрые одношаговые задачи, RU-контент (посты, скрипты, письма), рефакторинг одного файла, диалог | planning, multi-step, длинный контекст |
| 5 | `sonnet-agent` | claude-sonnet-5 | Anthropic | $medium-high | ~2-5s | 1M* | агентные задачи, multi-step с tool use, planning, длинный контекст, сложный дебаг, архитектура без рисков | простые задачи (там 4.6), security (там opus) |
| 6 | `fable-creative` | claude-fable-5 | Anthropic | $very_high (>2x Opus) | ~2-5min | 1M | нарратив, сторителлинг, уникальный формат - ТОЛЬКО когда Sonnet дал плоский результат | рутина, кодинг, типовые задачи - слишком дорог |
| 7 | `opus-architect` | claude-opus-4-8 | Anthropic | $high | ~5-10s | 200k | security аудит, необратимые prod-операции, adversarial review | задачи где справляется Sonnet 4.6/5 |

### Матрица "задача -> модель" (быстрый выбор)

| Тип задачи | Примеры | Модель | Почему |
|------------|---------|--------|--------|
| Классификация / тегирование | "это баг или фича?", сортировка тикетов, роутинг | `haiku-worker` | мгновенно, дешево, точно для бинарных решений |
| Валидация формата | проверить JSON, валидировать schema, парсить ответ | `haiku-worker` | не нужен глубокий reasoning, нужна скорость |
| Суммаризация / извлечение | конспект документа, выжимка из лога, перевод | `gemini-worker` | большой контекст, дешево |
| Первый черновик текста | драфт поста, набросок письма, outline | `gemini-worker` | дешевый старт, потом доработка Sonnet |
| Фокусный кодинг | написать функцию, рефакторинг, тест | `openai-worker` | заточен под код, быстрый |
| RU-контент / быстрые правки | пост, скрипт продаж, письмо, 1-файловый edit | `sonnet-engineer` (4.6) | быстро, хорошее RU, без лишней стоимости |
| Агентная / multi-step задача | воркфлоу с инструментами, end-to-end автоматизация | `sonnet-agent` (5) | самостоятельно планирует, не застревает |
| Сложный дебаг | traceback + контекст, "2 часа не могу понять" | `sonnet-agent` (5) | превосходит 4.6 в длинном дебаге |
| Архитектура без рисков | выбор стека, проектирование пайплайна | `sonnet-agent` (5) | planning + reasoning, без цены Opus |
| Уникальный нарратив | история, метафора - только если Sonnet дал плоский результат | `fable-creative` | нестандартные ассоциации |
| Security / аудит | ревью безопасности, анализ уязвимостей, OWASP | `opus-architect` | нельзя экономить |
| Необратимые prod-операции | миграция БД, деплой в prod, публичный релиз | `opus-architect` | цена ошибки выше стоимости модели |

### Эскалация (автоматическая)

```
haiku-worker (классификация, gate-keeping)
  -> gemini-worker (большой объём, черновик)
  -> openai-worker (фокусный кодинг)
    -> sonnet-engineer [4.6] (быстрые задачи, RU-контент)
      -> sonnet-agent [5] (агентные, multi-step, planning, длинный контекст, сложный дебаг)
        -> fable-creative (только если Sonnet дал плоский результат)
        -> opus-architect (security, prod-риски, adversarial review)
```

---

## SKILLS — по задачным семьям

### Контент / Маркетинг / Продажи
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `copywriting` | ✅ | — | посты, лендинги, тексты для канала, продающие тексты |
| `senior-prompt-engineer` | ✅ | — | промпты для GPTs, системные промпты, оптимизация LLM |
| `sales-automator` | ✅ | — | скрипты продаж, follow-up, воронки ЗЕРОКОДЕР |
| `telegram-bot-builder` | ✅ | — | боты TG, автоматизация канала |
| `brainstorming` | ✅ | — | генерация идей перед любой фичей или контентом |
| `ai-news-to-social` | ✅ | — | AI-новость → JSON-контент для 5 платформ в стиле ИИ ЭКЗОСКЕЛЕТ |
| `social-media-multi` | ✅ | — | публикация на 8 платформ: TG/VK/IG/Дзен/ОК/Rutube/YT/X |
| `carousel-creator` | ✅ | — | карусель, слайды для соцсетей, 7 сценариев (охваты/подписка/экспертиза/прогрев/продажа/комьюнити/вирусность) |
| `humanizer` | ✅ | — | убрать AI-след, сделать текст живым |
| `competitive-ads-extractor` | ✅ | — | анализ рекламы конкурентов из ad libraries |
| `marketing-psychology` | ✅ | — | психология в копирайтинге, ценообразовании, дизайне |
| `ceo-council` | conditional | — | стратегические решения, нужно 3+ точки зрения |
| `content-loop` | conditional | — | [loop, content, rubric, quality, writing |

### Дизайн / Медиа / Генерация изображений
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `photo-prompt-master` | ✅ | — | промпт для изображения, Midjourney, Stable Diffusion, DALL-E, Flux, Firefly, портрет, fashion, пейзаж |
| `canvas-design` | ✅ | — | постер, визуал, .png/.pdf дизайн |
| `algorithmic-art` | ✅ | — | генеративное искусство, p5.js |
| `excalidraw` | ✅ | — | диаграммы, визуализация архитектуры/потоков |
| `frontend-design` | ✅ | — | UI-дизайн, landing, web-компоненты |
| `design-extract` | conditional | — | извлечение дизайн-системы с живого сайта |
| `design-review` | conditional | — | визуальный аудит сайта |
| `design-systems-library` | conditional | — | бренд-референсы (Stripe, Apple, Tesla и др.) |
| `impeccable` | conditional | — | OKLCH, типографика, motion, UX writing |
| `ui-design-system` | conditional | — | дизайн-система с нуля |
| `ui-ux-pro-max` | conditional | — | комплексный UI/UX |
| `nano-banana` | ✅ | — | генерация картинок через Gemini, AI-визуал, слайды, карусели, портреты |

### Видеопроизводство / Контент
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `video-montage` | ✅ | — | рилсы, субтитры, монтаж, TTS, озвучка, видеопроизводство, антифингерпринт |

### Автоматизация / n8n / API
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `api-integration-specialist` | ✅ | — | n8n интеграции, webhook, OAuth, Telegram API |
| `context7-auto-research` | ✅ | — | документация библиотек (n8n nodes, Python libs) |
| `mcp-builder` | conditional | — | создание нового MCP сервера |

### Кодинг / Разработка
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `python-pro` | ✅ | — | Python скрипты, автоматизация, FastAPI |
| `senior-architect` | conditional | — | проектирование системы, выбор стека |
| `senior-fullstack` | conditional | — | полноценный веб-продукт с нуля |
| `ai-agents-architect` | conditional | — | архитектура AI-агентов |

### Ревью / Отладка / Безопасность
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `find-bugs` | ✅ | `code-review` | найти баги в git diff |
| `code-review` | fallback | — | ревью по Sentry-практикам |
| `vulnerability-scanner` | ✅ | — | OWASP, security audit |
| `github-publish` | conditional | — | github, publish, release, open-source, security |

### Планирование / Управление
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `planning` | ✅ | — | задачи >5 шагов, исследовательские проекты |
| `project-manager` | conditional | — | многонедельные проекты, риски, стейкхолдеры |
| `business-analyst` | conditional | — | анализ процессов, ROI |

### Файлы / Документы
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `xlsx-official` | ✅ | — | Excel файлы |
| `docx` | ✅ | — | Word файлы |
| `pptx` | ✅ | — | PowerPoint |
| `pdf-processing-pro` | ✅ | — | PDF обработка |

### AI / ML / Агенты / Промптинг
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `ai-agents-architect` | ✅ | — | архитектура AI-агентов, tool use, multi-agent |
| `ai-knowledge-architect` | ✅ | — | RAG, векторные базы, pgvector, Qdrant, knowledge base |
| `ai-stack-selector` | ✅ | — | выбор AI-инструмента из стека |
| `prompt-systems-engineering` | ✅ | — | промпт-инженерия для агентов, CoT, ReAct, RAG, ToT |
| `senior-prompt-engineer` | ✅ | — | промпты для GPTs, системные промпты, оптимизация LLM |
| `prompt-engineering-dspy` | conditional | — | DSPy, автоматическая оптимизация промптов |
| `llm-architect` | conditional | — | RAG pipeline, fine-tuning, vLLM, inference serving |
| `owasp-llm-security` | conditional | — | безопасность LLM-приложений, OWASP Top 10 для LLM |
| `agents-langchain` | conditional | — | LangChain агенты, цепочки, RAG |
| `agents-llamaindex` | conditional | — | LlamaIndex, индексирование документов |
### Мета / Обработка входящих
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `incoming-intel` | ✅ | — | разбери папку, переработай материалы, входящие, проанализируй папку, intel, новые материалы |

### Исследования / Аналитика / Рынок
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `arxiv-research` | ✅ | — | академические статьи, исследования, arXiv |
| `blogwatcher` | ✅ | — | мониторинг блогов, RSS, новости по теме |
| `stocks-analysis` | ✅ | — | цена акции, котировки, крипто, рыночная капитализация |
| `dcf-model` | ✅ | — | DCF-оценка бизнеса, стоимость стартапа |
| `market-researcher` | conditional | — | конкурентный анализ, TAM/SAM/SOM |
| `trend-analyst` | conditional | — | тренды, прогнозы, сценарное планирование |

### Obsidian / База знаний
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `obsidian-markdown` | ✅ | — | .md файлы в Obsidian, wikilinks, callouts, frontmatter |
| `obsidian-bases` | ✅ | — | .base файлы, таблицы, карточки, фильтры |
| `json-canvas` | ✅ | — | .canvas файлы, mind maps, flowcharts |
| `graphify` | ✅ | — | граф знаний, связи, NetworkX-обход |
| `notebooklm` | conditional | — | NotebookLM запросы, source-grounded ответы |

### Качество кода / Методологии
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `systematic-debugging` | ✅ | — | "не работает", ошибка, баг, debug |
| `test-driven-development` | ✅ | — | TDD, тест до кода, новый функционал |
| `spike` | ✅ | — | PoC, proof of concept, "попробуем", "это возможно?" |
| `spec-driven-development` | conditional | — | спецификация перед кодом |
| `karpathy-coding-defensive` | conditional | — | защита от LLM-ошибок, scope creep |
| `incremental-implementation` | conditional | — | вертикальные слайсы, feature flags |
| `doubt-driven-development` | conditional | — | adversarial review, проверка допущений |
| `smart-test-generator` | ✅ | — | генерация тестов для существующего кода |
| `auto-refactor-pro` | conditional | — | рефакторинг без изменения логики |
| `loop-build` | conditional | — | [loop, build, review, spec, adversarial |

### Оркестрация / Скиллы / Claude Code
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `claude-code-guide` | ✅ | — | вопросы про Claude Code, хуки, команды |
| `skill-creator` | ✅ | — | создание нового скилла |
| `claude-md-writer` | ✅ | — | создание/рефакторинг CLAUDE.md |
| `task-intake` | ✅ | — | подбор скиллов и инструментов под задачу |
| `agentic-orchestration` | conditional | — | multi-agent, git worktree, wave execution |
| `claude-subagents-library` | conditional | — | каталог 131+ субагентов |
| `session-context-mastery` | conditional | — | управление контекстом длинных сессий |
| `gsd-workflow` | conditional | — | GET SHIT DONE — многосессионная разработка |
| `hook-automation-patterns` | conditional | — | автоматизация через хуки |
| `context-memory-sync` | conditional | — | сохранение решений между сессиями |

### DevOps / CI/CD / Деплой
| skill | primary | fallback | trigger |
|-------|---------|---------|---------|
| `ci-cd-automation` | ✅ | — | pipelines, GitHub Actions, quality gates |
| `cicd-quick-setup` | ✅ | — | быстрый CI/CD, Docker, Railway, VPS, Vercel |
| `shipping-and-launch` | conditional | — | чеклист запуска, staged rollout, feature flags |

### Кибербезопасность (пакет: 754 скилла)
| subdomain group | trigger | lookup |
|----------------|---------|--------|
| Blue Team / Defense (198) | threat hunting, SOC, SIEM, incident response, EDR, ransomware, phishing, detection rules | `~/.claude/skills/cybersecurity-skills/skills/` |
| Offensive / Red Team (49) | pentest, red team, adversary simulation, C2, exploitation | то же |
| Threat Intelligence (89) | OSINT, malware analysis, APT, STIX/TAXII, reverse engineering | то же |
| Cloud & Container (110) | AWS/Azure/GCP security, Docker/K8s security, zero-trust | то же |
| Application Security (104) | XSS, SQLi, API abuse, SAST/DAST, DevSecOps, mobile security | то же |
| Network & Infrastructure (76) | firewall, IDS/IPS, packet capture, OT/ICS, SCADA | то же |
| Identity & Access (36) | AD, Kerberos, OAuth, SAML, privilege escalation | то же |
| Digital Forensics (37) | disk image, memory forensics, artifacts, timeline | то же |
| Cryptography (17) | TLS, PKI, crypto attacks, key management | то же |
| Governance & Compliance (38) | vulnerability management, compliance, SBOM, AI security | то же |

> **Как использовать:** при запросе по cybersecurity → grep `index.json` по ключевым словам → читать `skills/<name>/SKILL.md`.
> **Source:** `mukul975/Anthropic-Cybersecurity-Skills` (Apache-2.0)

### ДУБЛИ — не триггерить
| skill | статус | заменяет |
|-------|--------|---------|
| `xlsx` | ДУБЛЬ | используй `xlsx-official` |
| `code-reviewer` | ДУБЛЬ | используй `find-bugs` + `code-review` |
| `git-commit-helper` | ДУБЛЬ | используй `git-workflow-manager` |
| `frontend-design` | ДУБЛЬ | используй `ui-ux-pro-max` |
| `security-best-practices` | ДУБЛЬ | используй `vulnerability-scanner` |

---

## MCP СЕРВЕРЫ

### Активные (CLI-реестр)
| name | цель | когда использовать | overhead |
|------|------|-------------------|---------|
| `notebooklm` | Google NotebookLM | source-grounded ответы, исследования с документами | medium |
| `google` | Gmail, Calendar, Drive, Docs, Sheets, YouTube | работа с Google-сервисами | medium |
| `filesystem` | доступ к your home directory | чтение/запись файлов вне рабочей директории | low |
| `n8n` | управление воркфлоу n8n | работа с воркфлоу напрямую (Bearer JWT) | medium |
| `ruflo` | агенты, swarm, память, neural patterns, GitHub PR | сложная оркестрация, 314 инструментов | high |
| `playwright` | автоматизация браузера | скрапинг, UI тестирование, навигация | medium |
| `claude_ai_Notion` | Notion API | заметки, базы данных Notion | medium |
| `claude_ai_Google_Calendar` | Google Calendar | события, расписание | low |
| `claude_ai_Google_Drive` | Google Drive | файлы, поиск, метаданные | low |
| `claude_ai_Microsoft_Learn` | Microsoft/Azure docs | документация Microsoft | low |

### Заменены CLI-инструментами
| name | замена | почему |
|------|--------|--------|
| `github` MCP | `gh` CLI | zero overhead, GH_TOKEN в .bashrc |

---

## ХУКИ

| hook | триггер | действие | статус |
|------|---------|---------|--------|
| `smart-commit/Edit` | Edit файла в git репо | auto git commit | ✅ активен |
| `smart-commit/Write` | Write файла в git репо | auto git commit | ✅ активен |
| `security-scan` | Edit\|Write любого файла | grep на hardcoded secrets | ✅ активен (лёгкий) |


*Параметры Sonnet 5 (1M контекст, стоимость) требуют верификации по официальной документации.
