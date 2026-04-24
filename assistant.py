#!/usr/bin/env python3
"""
Claude API Assistant — Полный запуск Claude на $5/месяц
Использует API Anthropic для работы с Claude 3.5 Sonnet

Usage:
    python assistant.py          # Обычный чат
    python assistant.py --log    # С логированием
    python assistant.py --no-history  # Без истории
"""

import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic

# Загружаем переменные окружения
load_dotenv()

class ClaudeAssistant:
    def __init__(self, config_file="config.json", enable_logging=False, enable_history=True):
        """Инициализация ассистента с конфигом"""

        # Загружаем конфиг
        with open(config_file, 'r', encoding='utf-8') as f:
            self.config = json.load(f)

        # Инициализируем Anthropic клиент
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            print("❌ ОШИБКА: API key не найден!")
            print("📝 Создай файл .env и добавь: ANTHROPIC_API_KEY=sk-ant-...")
            sys.exit(1)

        self.client = Anthropic(api_key=api_key)

        # Загружаем системный промпт
        system_prompt_file = self.config.get('system_prompt_file', 'system_prompt.txt')
        with open(system_prompt_file, 'r', encoding='utf-8') as f:
            self.system_prompt = f.read()

        # История разговора
        self.conversation_history = []
        self.enable_logging = enable_logging
        self.enable_history = enable_history
        self.history_file = self.config.get('history_file', 'history.json')

        # Загружаем историю если нужна
        if self.enable_history:
            self.load_history()

        # Логирование
        self.log_file = f"logs/chat_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
        if self.enable_logging:
            Path("logs").mkdir(exist_ok=True)

    def load_history(self):
        """Загружаем историю разговора"""
        if Path(self.history_file).exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    self.conversation_history = json.load(f)
                print(f"✅ История загружена ({len(self.conversation_history)} сообщений)")
            except:
                print("⚠️ Не удалось загрузить историю, начинаем с нуля")
                self.conversation_history = []

    def save_history(self):
        """Сохраняем историю разговора"""
        if self.enable_history:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.conversation_history, f, ensure_ascii=False, indent=2)

    def log_message(self, role, content):
        """Логируем сообщение в файл"""
        if self.enable_logging:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                f.write(f"[{timestamp}] {role.upper()}: {content}\n")

    def chat(self, user_message):
        """Отправляем сообщение и получаем ответ"""

        # Добавляем сообщение пользователя в историю
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Логируем
        self.log_message("user", user_message)

        try:
            # Отправляем запрос к Claude API
            response = self.client.messages.create(
                model=self.config.get('model', 'claude-3-5-sonnet-20241022'),
                max_tokens=self.config.get('max_tokens', 2048),
                temperature=self.config.get('temperature', 1.0),
                system=self.system_prompt,
                messages=self.conversation_history
            )

            # Извлекаем ответ
            assistant_message = response.content[0].text

            # Добавляем ответ в историю
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            # Логируем
            self.log_message("assistant", assistant_message)

            # Сохраняем историю
            self.save_history()

            # Показываем информацию об использовании
            usage = response.usage
            print(f"\n📊 Использовано: {usage.input_tokens} входящих, {usage.output_tokens} исходящих токенов")

            return assistant_message

        except Exception as e:
            print(f"❌ ОШИБКА: {str(e)}")
            # Удаляем последнее сообщение из истории если ошибка
            self.conversation_history.pop()
            return None

    def run_interactive(self):
        """Запускаем интерактивный чат"""
        print("\n" + "="*60)
        print("🤖 Claude Assistant (Claude 3.5 Sonnet)")
        print("="*60)
        print("💬 Напиши сообщение (или /exit для выхода)\n")

        while True:
            try:
                # Получаем ввод пользователя
                user_input = input("Ты: ").strip()

                # Проверяем команды
                if user_input.lower() in ['/exit', 'выход', 'quit']:
                    print("\n✅ До свидания! История сохранена.")
                    break

                if not user_input:
                    continue

                if user_input.lower() == '/clear':
                    self.conversation_history = []
                    self.save_history()
                    print("✅ История очищена")
                    continue

                if user_input.lower() == '/help':
                    print("""
Команды:
  /exit   - Выход из программы
  /clear  - Очистить историю
  /help   - Эта справка
  /stats  - Статистика сессии
                    """)
                    continue

                if user_input.lower() == '/stats':
                    msg_count = len([m for m in self.conversation_history if m['role'] == 'user'])
                    print(f"📊 Всего сообщений: {len(self.conversation_history)}")
                    print(f"👤 От пользователя: {msg_count}")
                    print(f"🤖 От ассистента: {len(self.conversation_history) - msg_count}")
                    continue

                # Отправляем сообщение
                print("\n🔄 Подожди...\n")
                response = self.chat(user_input)

                if response:
                    print(f"Claude: {response}\n")

            except KeyboardInterrupt:
                print("\n\n✅ До свидания!")
                break
            except Exception as e:
                print(f"❌ Ошибка: {str(e)}")


def main():
    """Главная функция"""
    parser = argparse.ArgumentParser(description='Claude API Assistant')
    parser.add_argument('--log', action='store_true', help='Включить логирование')
    parser.add_argument('--no-history', action='store_true', help='Не сохранять историю')

    args = parser.parse_args()

    # Создаём ассистента и запускаем
    assistant = ClaudeAssistant(
        enable_logging=args.log,
        enable_history=not args.no_history
    )

    assistant.run_interactive()


if __name__ == '__main__':
    main()
