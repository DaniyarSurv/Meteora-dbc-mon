import os

RPC_URL=os.getenv("RPC_URL","wss://rpc.shyft.to/?api_key=YOUR_KEY")
DBC_PROGRAM=os.getenv("DBC_PROGRAM","dbcij3LWUppWqq96dh6gJWwBifmcGfLSB5D4DuSMaqN")

TELEGRAM_TOKEN=os.getenv("TELEGRAM_TOKEN","")
TELEGRAM_CHAT_ID=os.getenv("TELEGRAM_CHAT_ID","")
ENABLE_TELEGRAM=os.getenv("ENABLE_TELEGRAM","true").lower() in ("1","true","yes")
