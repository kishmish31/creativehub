# -*- mode: python ; coding: utf-8 -*-
import os
import sys

# Используем текущую рабочую директорию (там, откуда запущен pyinstaller)
base_dir = os.getcwd()

a = Analysis(
    ['run.py'],
    pathex=[base_dir],
    binaries=[],
    datas=[
        (os.path.join(base_dir, 'templates'), 'templates'),
        (os.path.join(base_dir, 'staticfiles'), 'staticfiles'),
        (os.path.join(base_dir, 'users'), 'users'),
        (os.path.join(base_dir, 'projects'), 'projects'),
        (os.path.join(base_dir, 'creativehub'), 'creativehub'),
    ],
    hiddenimports=[
        'django.contrib.admin',
        'django.contrib.auth',
        'django.contrib.contenttypes',
        'django.contrib.sessions',
        'django.contrib.messages',
        'django.contrib.staticfiles',
        'users',
        'users.models',
        'users.views',
        'projects',
        'projects.models',
        'projects.views',
        'PIL',
        'PIL._tkinter_finder',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='CreativeHub',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None
)