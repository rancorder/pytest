#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_utils.py - ユーティリティ関数のテスト

テスト対象：
- generate_hash()
- exponential_backoff()
"""

import pytest
import sys
from pathlib import Path

# src/をパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tresure import generate_hash, exponential_backoff, CONFIG


class TestGenerateHash:
    """generate_hash()関数のテスト"""
    
    def test_generate_hash_basic(self):
        """基本的なハッシュ生成"""
        result = generate_hash("テスト商品", "10000")
        assert isinstance(result, str)
        assert len(result) == 8
    
    def test_generate_hash_consistency(self):
        """同じ入力は同じハッシュを生成"""
        name = "Nikon D850"
        price = "250000"
        
        hash1 = generate_hash(name, price)
        hash2 = generate_hash(name, price)
        
        assert hash1 == hash2
    
    def test_generate_hash_different_inputs(self):
        """異なる入力は異なるハッシュを生成"""
        hash1 = generate_hash("Canon EOS R5", "500000")
        hash2 = generate_hash("Nikon Z9", "500000")
        
        assert hash1 != hash2
    
    def test_generate_hash_price_difference(self):
        """価格が違えばハッシュも違う"""
        name = "Sony α7 IV"
        
        hash1 = generate_hash(name, "300000")
        hash2 = generate_hash(name, "350000")
        
        assert hash1 != hash2
    
    def test_generate_hash_empty_string(self):
        """空文字列でもハッシュ生成可能"""
        result = generate_hash("", "")
        assert isinstance(result, str)
        assert len(result) == 8


class TestExponentialBackoff:
    """exponential_backoff()関数のテスト"""
    
    def test_exponential_backoff_first_attempt(self):
        """1回目のリトライは基本遅延時間"""
        delay = exponential_backoff(1)
        assert delay == CONFIG.BASE_RETRY_DELAY
    
    def test_exponential_backoff_second_attempt(self):
        """2回目のリトライは2倍"""
        delay = exponential_backoff(2)
        expected = CONFIG.BASE_RETRY_DELAY * 2
        assert delay == expected
    
    def test_exponential_backoff_third_attempt(self):
        """3回目のリトライは4倍"""
        delay = exponential_backoff(3)
        expected = CONFIG.BASE_RETRY_DELAY * 4
        assert delay == expected
    
    def test_exponential_backoff_max_delay(self):
        """最大遅延時間を超えない"""
        delay = exponential_backoff(10)
        assert delay <= CONFIG.MAX_RETRY_DELAY
    
    def test_exponential_backoff_custom_params(self):
        """カスタムパラメータでの動作"""
        delay = exponential_backoff(2, base_delay=5, max_delay=50)
        assert delay == 10  # 5 * 2^1
    
    def test_exponential_backoff_max_with_custom(self):
        """カスタム最大値を超えない"""
        delay = exponential_backoff(10, base_delay=10, max_delay=100)
        assert delay == 100


class TestConfig:
    """設定クラスのバリデーションテスト"""
    
    def test_config_base_url_valid(self):
        """BASE_URLが正しい形式"""
        assert CONFIG.BASE_URL.startswith(('http://', 'https://'))
    
    def test_config_chatwork_token_valid(self):
        """ChatWorkトークンが有効な長さ"""
        assert len(CONFIG.CHATWORK_TOKEN) >= 10
    
    def test_config_timeouts_positive(self):
        """タイムアウト設定が正の値"""
        assert CONFIG.PAGE_LOAD_TIMEOUT > 0
        assert CONFIG.SELECTOR_TIMEOUT > 0
    
    def test_config_retries_in_range(self):
        """リトライ回数が妥当な範囲"""
        assert 1 <= CONFIG.MAX_RETRIES <= 10
    
    def test_config_circuit_breaker_valid(self):
        """Circuit Breaker設定が妥当"""
        assert CONFIG.CIRCUIT_BREAKER_THRESHOLD >= 3
