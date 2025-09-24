@echo off
REM 作業ディレクトリに移動
cd /d C:\Users\lightbox\work\python\chrome_auto

REM 仮想環境を有効化
call .venv\Scripts\activate.bat

REM Pythonスクリプトを実行
python automation.py
