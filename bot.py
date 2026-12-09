import os
import time
import requests

TOKEN = open("token.txt").read().strip()
CHAT_ID = open("chatid.txt").read().strip()

def avisar(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": mensaje
    }, timeout=20)

avisar("Bot de avisos de citas NIE conectado correctamente.")
