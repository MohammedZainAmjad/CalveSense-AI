"""SMS integration placeholder. No messages are sent by this scaffold."""
import os

def send_alert(message: str, phone_number: str) -> None:
    provider = os.getenv("SMS_PROVIDER", "")
    if not provider:
        raise RuntimeError("Configure an SMS provider before enabling notifications.")
    raise NotImplementedError("Implement the selected provider API; never commit credentials.")

if __name__ == "__main__":
    print("SMS module placeholder: no messages are sent.")
