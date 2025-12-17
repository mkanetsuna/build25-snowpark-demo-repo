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

## 参考情報

- [Snowpark Python Documentation](https://docs.snowflake.com/en/developer-guide/snowpark/python/index)
- [Local Testing Framework](https://docs.snowflake.com/en/developer-guide/snowpark/python/testing-locally)
