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
