@echo off
echo Сборка статических файлов...
python manage.py collectstatic --noinput
echo Запуск PyInstaller...
pyinstaller CreativeHub.spec --clean
echo Готово! .exe находится в папке dist\CreativeHub\
pause