# ───────────────────────────────
# ライブラリ
# ───────────────────────────────
from fastapi import FastAPI
from routers import sample
# ───────────────────────────────
# fastapi CLI 実行(dockerコンテナ内実行の場合)
# uv run fastapi dev src/main.py --host 0.0.0.0
#
# 自動対話型の API ドキュメント
# http://127.0.0.1:8000/docs
#
# 代替の API ドキュメント
# http://127.0.0.1:8000/redoc
#
# ───────────────────────────────
app = FastAPI(title="fast_api")
app.include_router(sample.router)