#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_file_operations.py - ファイル操作のテスト

テスト対象：
- atomic_write
"""

import pytest
import sys
from pathlib import Path

# src/をパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tresure import atomic_write


class TestAtomicWrite:
    """atomic_write関数のテスト"""
    
    def test_atomic_write_success(self, tmp_path):
        """正常なファイル書き込み"""
        target_file = tmp_path / "test.txt"
        test_content = "Hello, World!"
        
        with atomic_write(target_file) as temp_file:
            temp_file.write_text(test_content)
        
        # ファイルが作成されている
        assert target_file.exists()
        assert target_file.read_text() == test_content
    
    def test_atomic_write_failure_rollback(self, tmp_path):
        """エラー時はロールバック（ファイルが残らない）"""
        target_file = tmp_path / "test_fail.txt"
        
        with pytest.raises(ValueError):
            with atomic_write(target_file) as temp_file:
                temp_file.write_text("Partial content")
                raise ValueError("Intentional error")
        
        # ターゲットファイルは作成されない
        assert not target_file.exists()
    
    def test_atomic_write_creates_directory(self, tmp_path):
        """ディレクトリがあればファイル作成"""
        subdir = tmp_path / "subdir"
        subdir.mkdir()
        target_file = subdir / "test.txt"
        
        with atomic_write(target_file) as temp_file:
            temp_file.write_text("Content in subdir")
        
        assert target_file.exists()
        assert target_file.read_text() == "Content in subdir"
