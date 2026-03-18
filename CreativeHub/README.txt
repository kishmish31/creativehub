CreativeHub.Collab - Платформа творческой коллаборации

============================================================
СОДЕРЖАНИЕ ПРОЕКТА:
- creativehub/   - настройки Django
- users/         - приложение пользователей
- projects/      - приложение проектов
- templates/     - HTML шаблоны
- static/        - CSS и другие статики
- media/         - загруженные файлы (создаётся при запуске)
- manage.py      - утилита Django
- run.py         - скрипт запуска для PyInstaller
- CreativeHub.spec - конфиг PyInstaller
- build_exe.bat  - скрипт для сборки .exe
- requirements.txt - зависимости

============================================================
ЗАПУСК В РЕЖИМЕ РАЗРАБОТКИ:
1. Установите Python 3.10+
2. Установите зависимости: pip install -r requirements.txt
3. Выполните миграции: python manage.py migrate
4. Создайте суперпользователя: python manage.py createsuperuser
5. Запустите сервер: python manage.py runserver
6. Откройте браузер на http://127.0.0.1:8000

============================================================
СБОРКА .exe ФАЙЛА:
1. Установите зависимости: pip install -r requirements.txt
2. Установите PyInstaller: pip install pyinstaller
3. Выполните build_exe.bat (двойным кликом)
   или вручную: python manage.py collectstatic --noinput
               pyinstaller CreativeHub.spec --clean
4. Готовый .exe находится в папке dist/CreativeHub/CreativeHub.exe
5. Запустите CreativeHub.exe — откроется консоль и браузер.

============================================================
СОСТАВ КОМАНДЫ (заполните свои имена):
- Иванов Иван – Team Lead / Backend
- Петрова Мария – Frontend Developer
- Сидоров Алексей – Базы данных / Backend
- Козлова Анна – Документация / Тестирование
Ссылка на Git: https://github.com/your-repo/creativehub-collab