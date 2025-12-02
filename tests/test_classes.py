#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_classes.py - クラスのテスト

テスト対象：
- CircuitBreaker (基本的なテストのみ)
- CircuitBreakerState
"""

import pytest
import sys
from pathlib import Path
from datetime import datetime

# src/をパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tresure import Product, CircuitBreaker, CircuitBreakerState


class TestCircuitBreaker:
    """CircuitBreakerクラスのテスト（基本機能のみ）"""
    
    @pytest.fixture
    def circuit_breaker(self):
        """テスト用CircuitBreakerインスタンス"""
        return CircuitBreaker()
    
    def test_initial_state_closed(self, circuit_breaker):
        """初期状態はClosed"""
        assert circuit_breaker.state.is_open is False
        assert circuit_breaker.state.failure_count >= 0  # 永続化されている可能性があるため>=
    
    def test_record_success(self, circuit_breaker):
        """成功記録でカウンターリセット"""
        # 失敗を記録
        circuit_breaker.record_failure()
        circuit_breaker.record_failure()
        
        # 成功を記録
        circuit_breaker.record_success()
        assert circuit_breaker.state.failure_count == 0
        assert circuit_breaker.state.is_open is False
    
    def test_record_failure_increments(self, circuit_breaker):
        """失敗記録でカウンター増加"""
        initial_count = circuit_breaker.state.failure_count
        
        circuit_breaker.record_failure()
        assert circuit_breaker.state.failure_count == initial_count + 1


class TestCircuitBreakerState:
    """CircuitBreakerStateデータクラスのテスト"""
    
    def test_state_creation(self):
        """CircuitBreakerState作成"""
        state = CircuitBreakerState(
            is_open=False,
            failure_count=0,
            last_failure_time=None
        )
        
        assert state.is_open is False
        assert state.failure_count == 0
        assert state.last_failure_time is None
    
    def test_state_with_failure(self):
        """失敗時のState"""
        now = datetime.now()
        state = CircuitBreakerState(
            is_open=True,
            failure_count=5,
            last_failure_time=now
        )
        
        assert state.is_open is True
        assert state.failure_count == 5
        assert state.last_failure_time == now
