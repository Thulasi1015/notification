
import requests
import time
import sys

BASE_URL = "http://localhost:8000"

def wait_for_server(retries=5, delay=1):
    for i in range(retries):
        try:
            response = requests.get(f"{BASE_URL}/health")
            if response.status_code == 200:
                print("Server is up and running!")
                return True
        except requests.exceptions.ConnectionError:
            print(f"Waiting for server... ({i+1}/{retries})")
            time.sleep(delay)
    return False

def test_health():
    print("\nTesting /health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Health check failed: {e}")

def test_send_otp():
    print("\nTesting /api/email/otp endpoint...")
    payload = {
        "email": "test@example.com",
        "user_name": "Test User",
        "validity_minutes": 15
    }
    try:
        # Note: This might fail if SMTP is not actually reachable/configured for 'test@example.com' 
        # but we are testing the API contract here.
        response = requests.post(f"{BASE_URL}/api/email/otp", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"OTP test failed: {e}")


if __name__ == "__main__":
    original_stdout = sys.stdout
    with open("api_test_results.txt", "w") as f:
        sys.stdout = f
        if wait_for_server():
            test_health()
            test_send_otp()
        else:
            print("Server failed to start.")
        sys.stdout = original_stdout

