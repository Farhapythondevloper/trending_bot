from bot.client import get_client

try:

    client=get_client()

    result=client.futures_account_balance()

    print(
        "Connected Successfully"
    )

    print(result)

except Exception as e:

    print(
        f"Connection Failed:{e}"
    )


from dotenv import load_dotenv
import os

load_dotenv()

