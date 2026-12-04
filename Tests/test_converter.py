from converter import convert


# Test 1: Convert 1 Daler to Mark
def test_daler_to_mark():
    assert convert(1, "Daler", "Mark") == 4.0

# Test 2: Convert 2 Mark to Öre
def test_mark_to_ore():
    assert convert(2, "Mark", "Öre") == 16.0

# Test 3: Convert 1 Daler to Penning
def test_daler_to_penning():
    assert convert(1, "Daler", "Penning") == 768

