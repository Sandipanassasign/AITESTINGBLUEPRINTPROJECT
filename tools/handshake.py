import urllib.request
import json
import time

def handshake():
    url = "http://localhost:11434/api/generate"
    model = "llama3.2:3b" # Using the specific tag found
    prompt = "Hello! Are you ready to generate test cases? Please reply with 'Yes, I am ready.'"

    data = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    print(f"📡 Initiating Handshake with {model} at {url}...")
    start_time = time.time()

    try:
        req = urllib.request.Request(
            url, 
            data=json.dumps(data).encode('utf-8'), 
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            duration = time.time() - start_time
            
            print(f"✅ Handshake Successful! (Time: {duration:.2f}s)")
            print(f"🤖 Response: {result.get('response', 'No response field found')}")
            return True

    except urllib.error.URLError as e:
        print(f"❌ Handshake Failed: Connection Error - {e}")
        return False
    except Exception as e:
        print(f"❌ Handshake Failed: {e}")
        return False

if __name__ == "__main__":
    if handshake():
        exit(0)
    else:
        exit(1)
