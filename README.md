# practice-pyinstaller

Python プログラムを実行形式に変換する PyInstaller 用のサンプルプログラム

## ファイル構成

```
practice-pyinstaller/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── counter.py
├── main.spec
├── pyproject.toml
└── README.md
```

## 実行方法

1. 環境のセットアップ

```bash
uv sync
```

2. プログラムの起動

```bash
python -m app.main
```

3. PyInstaller でのビルド

- あらかじめ PyInstaller の場所を確認する

```bash
where pyinstaller
# プロジェクト内の .venv/ 以下に存在していればOK
```

- 以下コマンドでビルドを実行

```bash
pyinstaller main.spec
```

- 他のライブラリを使用する場合は `main.spec` を編集し、 `datas=copy_metadata()` 内に追記する

```python
from PyInstaller.utils.hooks import copy_metadata

a = Analysis(
    ['app/main.py'],
    pathex=[],
    datas=copy_metadata('readchar'),
    ...
)
```

## 注意点

- 相対インポート（`from .module import ...`）を使用するとビルド時にエラーが発生する
