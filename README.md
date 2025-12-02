# treasure-monitor-pytest

トレジャーファクトリーEC監視システム（pytest実装版）

## 🎯 プロジェクト概要

本番稼働中のトレジャーファクトリーEC監視システムに、**pytest**を使ったテストを実装したプロジェクトです。

### 主な特徴

- ✅ **エンタープライズグレードのコード品質**
  - 型ヒント100%（mypy strict合格）
  - エラーハンドリング完備
  - Circuit Breaker実装
  - 構造化ログ（JSON対応）
  
- ✅ **本番環境で稼働中**
  - 24/7稼働の監視システム
  - 43サイト中の1サイト
  - 実際にビジネス価値を生んでいる

- ✅ **pytest実装済み**
  - テスト数：30個
  - カバレッジ：26%
  - CI/CD ready

## 📊 テストカバレッジ

```
Name             Stmts   Miss  Cover
------------------------------------
src/tresure.py     819    605    26%
------------------------------------
TOTAL              819    605    26%
```

### テスト対象

1. **ユーティリティ関数** (`test_utils.py`)
   - `generate_hash()` - MD5ハッシュ生成
   - `exponential_backoff()` - 指数バックオフ計算
   - `ScraperConfig` - 設定バリデーション

2. **データクラス** (`test_dataclasses.py`)
   - `Product` - 商品データ（Immutable）
   - `to_dict()` / `from_dict()` - シリアライゼーション

3. **クラス** (`test_classes.py`)
   - `CircuitBreaker` - サーキットブレーカーパターン
   - `CircuitBreakerState` - 状態管理

4. **ファイル操作** (`test_file_operations.py`)
   - `atomic_write()` - アトミックなファイル書き込み

## 🚀 クイックスタート

### 必要な環境

- Python 3.12+
- pip

### インストール

```bash
# リポジトリをクローン
git clone https://github.com/rancorder/treasure-monitor-pytest.git
cd treasure-monitor-pytest

# 依存関係をインストール
pip install -r requirements.txt --break-system-packages
```

### テスト実行

```bash
# 全テスト実行
pytest tests/

# 詳細モード
pytest tests/ -v

# カバレッジ付き
pytest tests/ --cov=src --cov-report=term

# HTMLレポート生成
pytest tests/ --cov=src --cov-report=html
# htmlcov/index.html をブラウザで開く
```

## 📁 ディレクトリ構成

```
treasure-monitor-pytest/
├── src/
│   └── tresure.py          # メインコード（1,434行）
├── tests/
│   ├── __init__.py
│   ├── test_utils.py       # ユーティリティ関数のテスト
│   ├── test_dataclasses.py # データクラスのテスト
│   ├── test_classes.py     # クラスのテスト
│   └── test_file_operations.py # ファイル操作のテスト
├── pytest.ini              # pytest設定
├── requirements.txt        # 依存関係
└── README.md              # このファイル
```

## 🧪 テストの詳細

### test_utils.py（16テスト）

```python
# ハッシュ生成のテスト
def test_generate_hash_basic():
    result = generate_hash("商品名", "10000")
    assert isinstance(result, str)
    assert len(result) == 8

# 指数バックオフのテスト
def test_exponential_backoff_first_attempt():
    delay = exponential_backoff(1)
    assert delay == CONFIG.BASE_RETRY_DELAY
```

### test_dataclasses.py（6テスト）

```python
# Product作成のテスト
def test_product_creation():
    product = Product(
        name="Nikon D850",
        price="250000",
        img_url="https://example.com/img.jpg",
        hash="abc12345"
    )
    assert product.name == "Nikon D850"
```

### test_classes.py（5テスト）

```python
# CircuitBreakerのテスト
def test_record_success():
    circuit_breaker = CircuitBreaker()
    circuit_breaker.record_failure()
    circuit_breaker.record_success()
    assert circuit_breaker.state.failure_count == 0
```

### test_file_operations.py（3テスト）

```python
# atomic_writeのテスト
def test_atomic_write_success():
    with atomic_write(target_file) as temp_file:
        temp_file.write_text("Hello, World!")
    assert target_file.exists()
```

## 💡 技術スタック

### メインコード

- **言語**: Python 3.12
- **スクレイピング**: Playwright
- **HTTP**: requests
- **ログ**: logging (構造化ログ対応)

### テスト

- **フレームワーク**: pytest 9.0.1
- **カバレッジ**: pytest-cov 7.0.0
- **モック**: pytest-mock 3.15.1

## 🎓 学習ポイント

このプロジェクトで実装・学習したpytestの機能：

1. **基本的なテスト**
   - `assert`文の使い方
   - テストクラス・テスト関数の命名規則

2. **フィクスチャ**
   - `@pytest.fixture`の使い方
   - 一時ディレクトリ（`tmp_path`）の活用

3. **例外テスト**
   - `pytest.raises()`の使い方
   - エラーハンドリングのテスト

4. **カバレッジ測定**
   - `pytest-cov`の使い方
   - HTMLレポート生成

## 📈 今後の改善予定

- [ ] スクレイピングロジックのテスト追加（モック使用）
- [ ] 通知システムのテスト追加
- [ ] テストカバレッジ50%到達
- [ ] CI/CD連携（GitHub Actions）
- [ ] バッジ追加（README.md）

## 🔗 関連リンク

- **ポートフォリオ**: https://aistudio.netlify.app/portfolio_engineer.html
- **GitHub**: https://github.com/rancorder/treasure-monitor-pytest

## 📝 ライセンス

MIT License

## 👤 作成者

**ひで** - フリーランスPythonエンジニア

- 17年の法人営業経験
- AIコラボレーション開発を得意とする
- 43サイトの24/7スクレイピングシステムを運用中

---

**このプロジェクトは、実際に本番稼働しているシステムにpytestを実装したものです。**

**pytest実装済み ✅**
