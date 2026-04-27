import requests
from requests.auth import HTTPBasicAuth

ACCOUNT_SID = "AC75e0561511f413b17822ddf2b7d68fa0"
AUTH_TOKEN = "AuthToken"  # gerçek token
SERVICE_SID = "VA00ace4bb04e57f66235b83b392959334"
PHONE_NUMBER = "+905510795674"



def send_verification_code():
    url = f"https://verify.twilio.com/v2/Services/{SERVICE_SID}/Verifications"
    data = {
        "To": PHONE_NUMBER,
        "Channel": "sms"
    }

    response = requests.post(
        url,
        data=data,
        auth=HTTPBasicAuth(ACCOUNT_SID, AUTH_TOKEN)
    )

    return response.status_code == 201


def check_verification_code(code):
    url = f"https://verify.twilio.com/v2/Services/{SERVICE_SID}/VerificationCheck"
    data = {
        "To": PHONE_NUMBER,
        "Code": code
    }

    response = requests.post(
        url,
        data=data,
        auth=HTTPBasicAuth(ACCOUNT_SID, AUTH_TOKEN)
    )

    return response.json().get("status") == "approved"



print("📩 SMS doğrulama kodu gönderiliyor...")

if not send_verification_code():
    print("❌ SMS gönderilemedi")
    exit()

print("📲 Kod gönderildi")

while True:
    user_input = input("SMS ile gelen kodu gir (çıkmak için q): ")

    if user_input.lower() == "q":
        print("👋 Program kapatıldı")
        break

    if check_verification_code(user_input):
        print("✅ Doğru! Kod onaylandı")
        break
    else:
        print("❌ Yanlış kod, tekrar dene")



