from app.processor import load_inventory, calculate_total_value

def test_total_value():
    df = load_inventory()
    total = calculate_total_value(df)
    assert total == 10*2.5 + 5*1.2
