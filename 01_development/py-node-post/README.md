# 概要

イメージ「python:3.14.11-slim-trixie」を使用してuv、node.jsがインストールされた環境

|        | version |
| ------ | ------- |
| Python | 3.14.11 |
| UV     | 0.13.14 |
| Node   | 26.15.0 |

> バージョン確認
 
```sh
python --version
Python 3.14.11

uv --version
uv 0.13.14

node -v
v26.15.0
```

## ディレクトリ構成

> Host

```sh
./
├── work/
├── .dockerignore
├── .env
├── .gitignore
├── Dockerfile
├── compose.yaml
└── README.md
```

## .env.example

```sh
# プロジェクト名：小文字英数字と「-」・「_」のみ。
COMPOSE_PROJECT_NAME=projectname
POSTGRES_USER=example
POSTGRES_PASSWORD=example
POSTGRES_DB=example
```



