#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_dataclasses.py - データクラスのテスト

テスト対象：
- Product
"""

import pytest
import sys
from pathlib import Path

# src/をパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tresure import Product


class TestProduct:
    """Productデータクラスのテスト"""
    
    def test_product_creation(self):
        """基本的なProduct作成"""
        product = Product(
            name="Nikon D850",
            price="250000",
            img_url="https://example.com/img.jpg",
            hash="abc12345",
            item_id="ITM123456",
            item_url="https://example.com/item/123"
        )
        
        assert product.name == "Nikon D850"
        assert product.price == "250000"
        assert product.img_url == "https://example.com/img.jpg"
        assert product.hash == "abc12345"
        assert product.item_id == "ITM123456"
        assert product.item_url == "https://example.com/item/123"
    
    def test_product_with_minimal_fields(self):
        """必須フィールドのみでProduct作成"""
        product = Product(
            name="Canon EOS R5",
            price="500000",
            img_url="https://example.com/canon.jpg",
            hash="def67890"
        )
        
        assert product.name == "Canon EOS R5"
        assert product.price == "500000"
        assert product.img_url == "https://example.com/canon.jpg"
        assert product.hash == "def67890"
        assert product.item_id == ""
        assert product.item_url == ""
    
    def test_product_equality(self):
        """同じハッシュのProductは同じと判定"""
        product1 = Product(
            name="Sony α7 IV",
            price="300000",
            img_url="https://example.com/sony.jpg",
            hash="xyz11111"
        )
        
        product2 = Product(
            name="Sony α7 IV",
            price="300000",
            img_url="https://example.com/sony.jpg",
            hash="xyz11111"
        )
        
        # ハッシュが同じなら同じ商品
        assert product1.hash == product2.hash
    
    def test_product_inequality(self):
        """異なるハッシュのProductは異なる"""
        product1 = Product(
            name="Nikon Z9",
            price="700000",
            img_url="https://example.com/nikon1.jpg",
            hash="aaa11111"
        )
        
        product2 = Product(
            name="Nikon Z9",
            price="650000",  # 価格が違う
            img_url="https://example.com/nikon2.jpg",
            hash="bbb22222"
        )
        
        # ハッシュが違えば異なる商品
        assert product1.hash != product2.hash
    
    def test_product_to_dict(self):
        """Productを辞書に変換"""
        product = Product(
            name="Test Camera",
            price="100000",
            img_url="https://example.com/test.jpg",
            hash="test1234"
        )
        
        product_dict = product.to_dict()
        assert isinstance(product_dict, dict)
        assert product_dict['name'] == "Test Camera"
        assert product_dict['price'] == "100000"
        assert product_dict['hash'] == "test1234"
    
    def test_product_from_dict(self):
        """辞書からProductを作成"""
        data = {
            'name': 'Test Product',
            'price': '50000',
            'img_url': 'https://example.com/product.jpg',
            'hash': 'dict1234',
            'item_id': 'ID123',
            'item_url': 'https://example.com/item/123'
        }
        
        product = Product.from_dict(data)
        assert product.name == 'Test Product'
        assert product.price == '50000'
        assert product.img_url == 'https://example.com/product.jpg'
        assert product.hash == 'dict1234'
        assert product.item_id == 'ID123'
        assert product.item_url == 'https://example.com/item/123'
