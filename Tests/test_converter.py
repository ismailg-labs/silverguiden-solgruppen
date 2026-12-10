import pytest

from converter import (
    calculate_age_premium,
    calculate_coin_total,
    calculate_collector_value,
    calculate_metal_value,
    calculate_silver_weight,
    convert,
)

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

# Sprint 4: Tests for metal value, age premium and collector value

# Test 23: Calculate metal value for one Daler
def test_metal_value_one_daler():
    silver_weight = calculate_silver_weight({"Daler": 1})
    result = calculate_metal_value(silver_weight, 16.86)

    assert result == pytest.approx(418.63)


# Test 24: Calculate metal value for mixed coins
def test_metal_value_mixed_coins():
    silver_weight = calculate_silver_weight({
        "Daler": 1,
        "Mark": 2,
        "Skilling": 4
    })

    result = calculate_metal_value(silver_weight, 16.86)

    assert result == pytest.approx(silver_weight * 16.86, 2)


# Test 25: Calculate age premium for a coin from 1790
def test_age_premium_1790():
    result = calculate_age_premium(1790, 2026)

    assert result == 2360


# Test 26: Calculate collector value
def test_collector_value():
    result = calculate_collector_value(418.63, 2360)

    assert result == pytest.approx(2778.63)


# Test 27: Invalid silver price should raise ValueError
def test_metal_value_invalid_price():
    with pytest.raises(ValueError):
        calculate_metal_value(24.83, "abc")


# Test 28: Negative silver price should raise ValueError
def test_metal_value_negative_price():
    with pytest.raises(ValueError):
        calculate_metal_value(24.83, -1)


# Test 29: Future mint year should raise ValueError
def test_age_premium_future_year():
    with pytest.raises(ValueError):
        calculate_age_premium(2030, 2026)


# Test 30: Invalid mint year should raise ValueError
def test_age_premium_invalid_year():
    with pytest.raises(ValueError):
        calculate_age_premium("abc", 2026)
