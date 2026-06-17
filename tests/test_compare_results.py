import pandas as pd
from src.compare_results import compare_dataframes

def test_order_insensitive_match():
    a = pd.DataFrame({'x': [1, 2], 'y': ['a', 'b']})
    b = pd.DataFrame({'x': [2, 1], 'y': ['b', 'a']})
    assert compare_dataframes(a, b)['result_match'] is True
