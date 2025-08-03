from service import process_data

def api_entry(data):
    result = process_data(data)
    return {"result": result}
