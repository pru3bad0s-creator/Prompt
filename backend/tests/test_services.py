import pytest
from app.services import classify, normalize_import

def test_classifies_development():
    assert classify("error de Python en mi API")[0] == "Desarrollo"

def test_general_category():
    assert classify("texto sin términos reconocidos")[0] == "General"

def test_json_import():
    assert "hola" in normalize_import("thread.json", '[{"role":"user","content":"hola"}]')

def test_rejects_invalid_json():
    with pytest.raises(ValueError): normalize_import("bad.json", "{")

def test_rejects_unsupported_extension():
    with pytest.raises(ValueError): normalize_import("file.exe", "x")
