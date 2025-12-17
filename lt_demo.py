import snowflake.snowpark
from snowflake.snowpark import Session
from snowflake.snowpark.functions import col, sum as sum_, count, nullifzero

"""
Snowpark Pythonを高速に検証する Local Testing Frameworkの実践
=====================================================

このデモでは2つのパターンを検証する：
1. ✅ Local Testingで動作する基本操作（select, where, join, agg, limit）
2. ❌ Local Testingで未実装の関数（nullifzero） ※snowpark-python v1.44.0時点

使い方:
    python lt_demo.py
"""

# ============================================================================
# セッション作成
# ============================================================================

def create_local_session() -> Session:
    """ローカルテスト用セッション"""
    return Session.builder.config("local_testing", True).create()


def get_session():
    """セッションを作成"""
    return create_local_session()


# ============================================================================
# Demo 1: 動作する基本操作
# ============================================================================

def demo_working_operations(session: Session):
    """Local Testingで動作する基本操作のデモ"""

    print("=" * 70)
    print("\n✅ Demo 1: 基本操作（Local Testingで動作）")
    print("=" * 70)

    # サンプルデータ作成
    print("\nサンプルデータ作成")
    df1 = session.create_dataframe([
        [1, "Alice", 100],
        [2, "Bob", 200],
        [3, "Charlie", None],
    ], schema=["id", "name", "value"])

    df2 = session.create_dataframe([
        [1, "Engineering"],
        [2, "Sales"],
    ], schema=["id", "department"])

    print("  - df1: 社員データ (id, name, value)")
    print("  - df2: 部署データ (id, department)")

    # 1. SELECT
    print("\n1️⃣  SELECT ")
    result = df1.select("id", "name")
    result.show()

    # 2. WHERE
    print("\n2️⃣  WHERE ")
    result = df1.where(col("value") > 100)
    result.show()

    # 3. JOIN
    print("\n3️⃣  JOIN ")
    result = df1.join(df2, "id")
    result.show()

    # 4. GROUP BY + AGG
    print("\n4️⃣  GROUP BY + AGG ")
    result = df1.groupBy("name").agg(
        sum_("value").alias("total_value"),
        count("*").alias("count")
    )
    result.show()

    # 5. LIMIT
    print("\n5️⃣  LIMIT ")
    result = df1.limit(2)
    result.show()


# ============================================================================
# Demo 2: localtestingにおいて未実装の操作: nullifzero関数
# ============================================================================

def demo_nullifzero(session: Session):
    """nullifzero関数のデモ（Local Testingで未実装）"""

    print("=" * 70)
    print("\n\n❌ Demo 2: localtestingにおいて未実装の操作: nullifzero関数")
    print("=" * 70)

    # サンプルデータ作成（0を含む）
    df = session.create_dataframe([
        [1, "Alice", 0],
        [2, "Bob", 100],
        [3, "Charlie", 0],
        [4, "David", 200],
    ], schema=["id", "name", "value"])

    print("\nサンプルデータ (valueに0を含む)")
    df.show()

    print("\nnullifzero()を使って0をNULLに変換すると...")

    try:
        result = df.select(
            col("id"),
            col("name"),
            nullifzero(col("value")).alias("value_null")
        )
        result.show()

    except Exception as e:
        print(f"{type(e).__name__}: {str(e)}")


# ============================================================================
# main
# ============================================================================

def main():
    # セッション作成
    session = get_session()

    # モード表示
    print("\n実行モード: ローカルテスト")
    print(f"Snowparkバージョン: {snowflake.snowpark.__version__}")

    try:
        # Demo 1: 動作する操作
        demo_working_operations(session)

        # Demo 2: nullifzero関数
        demo_nullifzero(session)

    finally:
        session.close()


if __name__ == "__main__":
    main()
