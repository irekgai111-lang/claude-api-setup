# ⚡ БЫСТРЫЙ СТАРТ — 3 МИНУТЫ

## Шаг 1: Скачать с GitHub (30 сек)

```bash
# Выбери папку где хочешь
cd ~/projects  # или куда угодно

# Скачай репозиторий
git clone https://github.com/irekgai111-lang/claude-api-setup.git
cd claude-api-setup
```

## Шаг 2: Установить зависимости (1 мин)

```bash
# Установи Python пакеты
pip install -r requirements.txt

# Проверь что установилось
python -c "import anthropic; print('✅ OK')"
```

## Шаг 3: Настроить API ключ (30 сек)

```bash
# Скопируй пример конфига
cp .env.example .env

# Открой .env в текстовом редакторе (VSCode, Notepad++)
# И замени: ANTHROPIC_API_KEY=sk-ant-ВАШ_КЛЮЧ_ЗДЕСЬ

# На Mac/Linux: nano .env (или vim .env)
```

## Шаг 4: Запустить! (30 сек)

```bash
python assistant.py
```

Готово! 🎉

---

## 💰 Откуда взять API ключ

1. Перейди на https://console.anthropic.com
2. Создай аккаунт (требует карта)
3. Нажми "API keys"
4. Нажми "Create new key"
5. Скопируй ключ (он никогда не повторится!)
6. Вставь в .env

**Стоимость:** ~$5/месяц за нормальное использование

---

## 🆘 Если что-то не работает

### Python не установлен
```bash
# Скачай с https://python.org (версия 3.10+)
# Или через Homebrew (Mac):
brew install python@3.11
```

### Ошибка "API key not found"
```bash
# Проверь что .env файл создан:
ls -la .env

# И там есть API ключ:
cat .env
```

### ModuleNotFoundError
```bash
# Переустанови зависимости:
pip install -r requirements.txt --force-reinstall
```

### Медленно работает
- Обычная скорость: 2-5 сек на ответ
- Интернет хороший?
- Сервер Anthropic работает? (проверь их статус)

---

## 📞 Нужна помощь?

- 📖 Полная инструкция: читай `README.md`
- 🔧 Конфигурация: смотри `config.json`
- 🤖 Система промптов: `system_prompt.txt`
- 📝 История: сохраняется в `history.json`
- 📊 Логи: в папке `logs/` (если запустить с `--log`)

---

## 🚀 Команды в чате

Во время работы:
- `/exit` — выход
- `/clear` — очистить историю
- `/stats` — статистика
- `/help` — справка

---

**Всё работает? Идёшь в `README.md` для полной информации!** 🎯
