import pytest
from factory.scientific_memory import load_memory, update_scientific_memory

def test_corrupt_memory_is_preserved(tmp_path):
    p = tmp_path / "memory.json"
    original = b"{broken"
    p.write_bytes(original)
    with pytest.raises(ValueError):
        update_scientific_memory(p, [])
    assert p.read_bytes() == original

def test_missing_memory_initializes(tmp_path):
    p = tmp_path / "memory.json"
    assert load_memory(p)["events"] == []
    update_scientific_memory(p, [])
    assert load_memory(p)["events"] == []
