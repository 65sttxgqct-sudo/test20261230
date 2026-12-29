# 成果物1: Docker化＋API境界

まず動くもの。ローカル推論サーバーまたは小規模APIをコンテナ化し、落ち方とログを固めるための最小形。

## 課題
AIに丸投げせず、異常系・認可・例外・ログを指示して検証できる形にする。

## 接続先
- `GET /health` : ヘルスチェック
- `POST /infer` : `{"text": "..."}` を受け取り、結果を返す（現段階はプレースホルダ推論）

## 起動
```bash
docker build -t artifact1-docker-api .
docker run --rm -p 8000:8000 artifact1-docker-api
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/infer -H 'Content-Type: application/json' -d '{"text":"hello"}'
```

## 異常系
- 空のtext、型違い、長すぎるtextは400
- 不正なJSONは400
- 未知のパスは404
- 秘密情報はイメージに入れない。環境変数で渡す

## 評価
- 正常系: /health 200、/infer 200
- 異常系テスト: `python3 tests/test_validate.py`

## 出さないもの
核心の判断基準、現場の勘所、再現手順そのものは公開しない。ここでは成果物の存在、接続先、評価、異常系を通した事実までを示す。
