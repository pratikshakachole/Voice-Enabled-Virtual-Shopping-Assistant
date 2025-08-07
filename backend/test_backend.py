#!/usr/bin/env python3
"""
Simple test script for the voice shopping assistant backend
"""

import requests
import json

def test_backend():
    base_url = "http://localhost:5000"
    
    # Test health endpoint
    print("Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"Health check: {response.status_code} - {response.json()}")
    except requests.exceptions.ConnectionError:
        print("❌ Backend server is not running. Please start it with: python app.py")
        return False
    
    # Test voice commands
    test_commands = [
        "search for iPhone",
        "add MacBook to cart",
        "show cart",
        "find electronics"
    ]
    
    print("\nTesting voice commands...")
    for command in test_commands:
        try:
            response = requests.post(
                f"{base_url}/process-command",
                json={"command": command},
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ '{command}' -> {result.get('action')} - {result.get('message')}")
            else:
                print(f"❌ '{command}' -> Error {response.status_code}: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Error testing '{command}': {e}")
    
    return True

if __name__ == "__main__":
    print("🎤 Voice Shopping Assistant - Backend Test")
    print("=" * 50)
    test_backend() 