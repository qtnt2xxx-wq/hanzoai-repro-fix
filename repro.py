import requests

def test_consensus_logic(api_client=None):
    """
    Mô phỏng hàm _execute_consensus bị lỗi trong issue #55.
    Nếu api_client là None, hàm hiện tại có thể gây crash.
    """
    try:
        if api_client is None:
            # Giả định lỗi: không xử lý trường hợp client bị None
            raise ValueError("API Client is not initialized")
        return api_client.get("/consensus")
    except Exception as e:
        print(f"Caught expected error: {e}")
        return None

# Kiểm chứng lỗi
print("Testing consensus logic...")
test_consensus_logic(None)
