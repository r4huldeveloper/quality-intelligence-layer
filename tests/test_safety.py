from src.safety import is_read_only_sql

def test_select_is_safe():
    assert is_read_only_sql('SELECT * FROM orders')

def test_delete_is_not_safe():
    assert not is_read_only_sql('DELETE FROM orders')
