from converter import calculate_coin_total, convert

# Sprint 1 tests:


# Test 1: Convert 1 Daler to Mark
def test_daler_to_mark():
    assert convert(1, "Daler", "Mark") == 4.0


# Test 2: Convert 2 Mark to Öre
def test_mark_to_ore():
    assert convert(2, "Mark", "Öre") == 16.0


# Test 3: Convert 1 Daler to Penning
def test_daler_to_penning():
    assert convert(1, "Daler", "Penning") == 768


# Test 4: Convert 768 penning to daler
def test_penning_to_daler():
    assert convert(768, "Penning", "Daler") == 1.0


# Test 5: Convert 192 penning to mark
def test_penning_to_mark():
    assert convert(192, "Penning", "Mark") == 1.0


# Test 6: Convert 48 Penning to Öre
def test_penning_to_ore():
    assert convert(48, "Penning", "Öre") == 2.0


# Sprint 2 tests
# Checks the value of 24 Skilling
# 24 Skilling should equal 384 Pennings, 0.5 Daler, 2 Mark & 16 Öre


def test_24_skilling():
    total_converter_result = calculate_coin_total({"Skilling": 24})

    assert total_converter_result["Penningar"] == 384
    assert total_converter_result["Daler"] == 0.5
    assert total_converter_result["Mark"] == 2
    assert total_converter_result["Öre"] == 16
    assert total_converter_result["Skilling"] == 24

# Test 8: Convert 48 skilling to daler
def test_skilling_to_daler():
    assert convert(48, "Skilling", "Daler") == 1.0


# Test 9: Convert 1 daler to skilling
def test_daler_to_skilling():
    assert convert(1, "Daler", "Skilling") == 48.0

# Test 10: Calculate mixed coins from 1525 and 1790
def test_mixed_coins():
    result = calculate_coin_total({"Daler": 1, "Skilling": 24})
    assert result["Penningar"] == 1152
    assert result["Daler"] == 1.5
    assert result["Mark"] == 6
    assert result["Öre"] == 48
    assert result["Skilling"] == 72


import pytest
from converter import calculate_silver_weight


# Sprint 3: Silver weight tests

# Test 11: One Daler should contain 24.83 grams of silver
def test_silver_weight_one_daler():
    result = calculate_silver_weight({"Daler": 1})
    assert result == pytest.approx(24.83)


# Test 12: One Mark should contain 6.2075 grams
def test_silver_weight_one_mark():
    result = calculate_silver_weight({"Mark": 1})
    assert result == pytest.approx(24.83 * 192 / 768)


# Test 13: One Öre should contain approximately 0.776 grams
def test_silver_weight_one_ore():
    result = calculate_silver_weight({"Öre": 1})
    assert result == pytest.approx(24.83 * 24 / 768)


# Test 14: One Skilling should contain approximately 0.517 grams
def test_silver_weight_one_skilling():
    result = calculate_silver_weight({"Skilling": 1})
    assert result == pytest.approx(24.83 * 16 / 768)


# Test 15: One Penning should contain approximately 0.032 grams
def test_silver_weight_one_penning():
    result = calculate_silver_weight({"Penning": 1})
    assert result == pytest.approx(24.83 / 768)


# Test 16: Calculate silver weight for mixed coins
def test_silver_weight_mixed_coins():
    result = calculate_silver_weight({
        "Daler": 1,
        "Mark": 2,
        "Skilling": 4,
        "Penning": 10
    })

    expected = 24.83 * (
        768 + 2 * 192 + 4 * 16 + 10
    ) / 768

    assert result == pytest.approx(expected)


# Test 17: Zero coins should result in zero grams
def test_silver_weight_zero_coins():
    result = calculate_silver_weight({"Daler": 0})
    assert result == 0


# Test 18: Empty dictionary should result in zero grams
def test_silver_weight_empty_input():
    result = calculate_silver_weight({})
    assert result == 0


# Test 19: Negative coin amounts should raise ValueError
def test_silver_weight_negative_amount():
    with pytest.raises(ValueError):
        calculate_silver_weight({"Daler": -1})


# Test 20: Invalid text should raise ValueError
def test_silver_weight_invalid_amount():
    with pytest.raises(ValueError):
        calculate_silver_weight({"Daler": "abc"})


# Test 21: Unknown coin should raise ValueError
def test_silver_weight_invalid_coin():
    with pytest.raises(ValueError):
        calculate_silver_weight({"Unknown": 1})


# Test 22: None should raise ValueError
def test_silver_weight_none_amount():
    with pytest.raises(ValueError):
        calculate_silver_weight({"Daler": None})
