from service import process_data

def test_uppercase():
    assert process_data(" hello ") == "HELLO"
