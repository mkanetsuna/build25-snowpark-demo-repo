# Snowpark Python Local Testing Demo

Snowpark Pythonの Local Testing Framework を使用した実践デモプロジェクト。BUILD Meetup用です！

## セットアップ

### ローカル環境

```bash
# 依存パッケージのインストール
pip install -e .
```

### Dev Container (推奨)

## 実行方法

```bash
python lt_demo.py
```

## デモの内容

### Demo 1: 基本操作

Local Testing で動作する基本的な操作:
- SELECT
- WHERE
- JOIN
- GROUP BY + AGG
- LIMIT

### Demo 2: nullifzero関数

Local Testing で未実装の関数の例として `nullifzero()` を実行し、エラーを確認します。

## Version Upgrade Agent 🤖

このリポジトリには、依存関係のバージョンアップを自動化するGitHub Actionsワークフローが含まれています。

### 使用方法

1. GitHubリポジトリの **Actions** タブに移動
2. **Version Upgrade Agent** ワークフローを選択
3. **Run workflow** ボタンをクリック
4. 以下のパラメータを入力:
   - **Package name**: アップグレードしたいパッケージ名 (例: `snowflake-snowpark-python`)
   - **Target version**: 目標バージョン (例: `1.45.0` または `latest`)

### 何が起こるか

ワークフローは自動的に:
- ✅ 指定されたパッケージのバージョンを更新
- ✅ 新しいブランチを作成 (`upgrade/package-name-version-timestamp`)
- ✅ OpenAI Codexを使用して変更を分析
- ✅ 以下を含むPRを自動作成:
  - 変更の概要
  - 潜在的な破壊的変更や懸念事項
  - 手動レビューが必要な箇所
  - 推奨される次のステップ

### 必要な設定

ワークフローを使用する前に、以下のシークレットを設定してください:

- `OPENAI_API_KEY`: OpenAI APIキー (Codex分析用)

Settings → Secrets and variables → Actions → New repository secret から設定できます。

### 対応フォーマット

- Python: `pyproject.toml`, `requirements.txt`
- Node.js: `package.json`
- その他のフォーマットも追加可能

## 参考情報

- [Snowpark Python Documentation](https://docs.snowflake.com/en/developer-guide/snowpark/python/index)
- [Local Testing Framework](https://docs.snowflake.com/en/developer-guide/snowpark/python/testing-locally)
