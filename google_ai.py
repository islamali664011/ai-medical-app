import requests

API_KEY = "AIzaSyAZosggLZCOLhvHuHLC2frTLbnSRwYEKUE"


def analyze_symptoms(user_text):

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": API_KEY
    }

    prompt = f"""
    انت مساعد معلومات طبية تعليمية فقط.

    القواعد:
    - لا تعطي تشخيص نهائي
    - لا تعطي جرعات ادوية
    - اعطي احتمالات فقط
    - اعطي نصائح عامة فقط
    - اضف تحذير ان هذا ليس بديلا للطبيب

    الاعراض:
    {user_text}
    """

    data = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": prompt}]
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()

        try:
            return result["candidates"][0]["content"]["parts"][0]["text"]
        except:
            return str(result)
    else:
        return f"Error: {response.text}"
