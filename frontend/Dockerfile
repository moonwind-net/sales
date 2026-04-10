FROM node:20-alpine

WORKDIR /app

# 依存関係をインストール
COPY frontend/package.json .
RUN npm install

# アプリケーションコードをコピー
COPY frontend/ .

# ポート5173を公開
EXPOSE 5173

# 開発サーバーを起動
CMD ["npm", "run", "dev"]
