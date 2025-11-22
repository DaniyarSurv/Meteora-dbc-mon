import asyncio,json,websockets,re,time
from config import RPC_URL,DBC_PROGRAM,TELEGRAM_TOKEN,TELEGRAM_CHAT_ID,ENABLE_TELEGRAM
from filters import ticker_matches,mint_suffix_matches
from metadata import fetch_metaplex_metadata
from telegram import send_telegram

TARGET_INSTRUCTION="Instruction: initialize_virtual_pool_with_spl_token"
MINT_REGEX=r"[1-9A-HJ-NP-Za-km-z]{32,44}"

async def process_logs(logs):
    init=False
    mint=None

    for line in logs:
        if TARGET_INSTRUCTION in line:
            init=True
        m=re.search(MINT_REGEX,line)
        if m:
            mint=m.group(0)

    if not (init and mint): return

    ts=time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{ts}] 🔥 NEW DBC INIT")
    print("Mint:",mint)

    meta=await fetch_metaplex_metadata(mint)
    name=meta.get("name") if meta else None
    symbol=meta.get("symbol") if meta else None

    print("Name:",name)
    print("Symbol:",symbol)

    t_match,t_kw=ticker_matches(symbol or name or "")
    s_match,s_kw=mint_suffix_matches(mint)

    reasons=[]
    if t_match: reasons.append(f"ticker: {t_kw}")
    if s_match: reasons.append(f"suffix: {s_kw}")

    reason_text=", ".join(reasons) if reasons else "(no matches)"
    print("Reason:",reason_text)

    if reasons and ENABLE_TELEGRAM:
        msg=f"🔥 NEW TOKEN\nMint: {mint}\nName: {name}\nSymbol: {symbol}\nReason: {reason_text}"
        send_telegram(TELEGRAM_TOKEN,TELEGRAM_CHAT_ID,msg)

async def main():
    print("Connecting:",RPC_URL)
    async with websockets.connect(RPC_URL,ping_interval=20,ping_timeout=20) as ws:
        sub={
            "jsonrpc":"2.0",
            "id":1,
            "method":"logsSubscribe",
            "params":[
                {"mentions":[DBC_PROGRAM]},
                {"commitment":"processed"}
            ]
        }
        await ws.send(json.dumps(sub))
        print("Subscribed to DBC.")

        while True:
            try:
                msg=json.loads(await ws.recv())
                logs=msg.get("params",{}).get("result",{}).get("value",{}).get("logs",[])
                if logs:
                    await process_logs(logs)
            except Exception as e:
                print("Error:",e)
                await asyncio.sleep(1)

if __name__=="__main__":
    asyncio.run(main())
