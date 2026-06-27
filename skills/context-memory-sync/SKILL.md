---
name: context-memory-sync
description: This skill should be used when saving architectural decisions, project agreements, and session progress so context is never lost between coding sessions. Maintains a living project memory file that accelerates onboarding into the next session and prevents re-discussing settled decisions.
id: context-memory-sync
runtime: claude-only
canonical_path: ~/.claude/skills/context-memory-sync/SKILL.md
updated: 2026-05-15
tags: [context, memory, sync]
---

# Context Memory Sync

Saves what matters between sessions: decisions, architecture, agreements, current state.
Prevents "wait, why did we do it this way?" at the start of every session.

## When to Use

- "Сохрани что мы решили"
- "Запомни архитектурное решение"
- В конце рабочей сессии
- "Где мы остановились?"
- Начало сессии — загрузить контекст проекта

## Структура PROJECT_CONTEXT.md

Хранить в корне проекта или в `docs/PROJECT_CONTEXT.md`:

```markdown
# [Project Name] — Контекст

## Суть проекта (1 абзац)
...

## Стек
- Frontend: Next.js 14, TypeScript, Tailwind, Shadcn/ui
- Backend: FastAPI / Node.js / n8n
- DB: PostgreSQL (Supabase) / Google Sheets
- Deploy: Railway / VPS 72.56.104.126

## Архитектурные решения

### [Дата] — [Решение]
**Контекст:** почему возник вопрос
**Решение:** что выбрали
**Причина:** почему именно это
**Альтернативы:** что отвергли и почему

## API-контракты (актуальные)
...

## Структура БД (актуальная)
...

## Договорённости
- [ ] Список того что нельзя менять без обсуждения
- Неймингконвенции: camelCase для TS, snake_case для Python
- ...

## Текущий статус

### Сделано
- [x] ...

### В работе
- [ ] ...

### Следующий шаг
**Конкретно:** что делать в следующей сессии (1-2 предложения)

## Открытые вопросы
- [ ] Вопрос который надо решить
```

## Команды

### Сохранить решение в конце сессии
Попросить Mersi: "Сохрани в контекст: [что решили]"
→ Добавить запись в `## Архитектурные решения` с датой

### Загрузить контекст в начале сессии
Попросить Mersi: "Прочитай PROJECT_CONTEXT.md и введи меня в курс"
→ Прочитать файл и вывести краткое резюме: статус + следующий шаг

### Обновить статус
В конце каждой сессии обновить:
- `### Сделано` — что завершили
- `### В работе` — что не завершено
- `### Следующий шаг` — точная точка входа в следующий раз

## Интеграция с MEMORY.md

Для проектов User:
- Крупные архитектурные решения → `~/.claude/projects/.../memory/MEMORY.md`
- Детали конкретного проекта → `PROJECT_CONTEXT.md` в папке проекта
- Временный рабочий контекст → только в голове, не сохранять

## Шаблон записи решения

```markdown
### 2026-03-18 — Выбор БД для MVP

**Контекст:** нужно хранить 50-200 записей контента для канала
**Решение:** Google Sheets (не PostgreSQL)
**Причина:** нулевая инфраструктура, визуальный доступ через браузер, уже настроен в n8n
**Альтернативы:** SQLite (нет визуального доступа), Supabase (избыточно для MVP)
**Пересмотреть когда:** > 1000 записей или нужны сложные JOIN-запросы
```

## Автосохранение при работе

Если в ходе сессии принято решение с пометками:
- "договорились что...", "решили использовать...", "не будем делать..."
→ автоматически предложить добавить в PROJECT_CONTEXT.md

## Правила

- Не хранить временные данные (токены, текущие значения переменных)
- Не дублировать код — только решения и контракты
- Обновлять "Следующий шаг" в конце КАЖДОЙ сессии
- Дата в каждой записи решения — обязательна
