import pytest

def test_math_logic():
    # 로봇이 이 숫자를 계산하고 '0'을 반환할지 결정합니다.
    assert 1 + 1 == 2

def test_string_logic():
    # 간단한 문자열 테스트
    name = "edge_system"
    assert "edge" in name
