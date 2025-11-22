import base64,json
from solders.pubkey import Pubkey
from solders.rpc.requests import GetAccountInfo
from solders.rpc.async_client import AsyncClient

METADATA_PROGRAM=Pubkey.from_string("metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s")

async def fetch_metaplex_metadata(mint: str, rpc="https://api.mainnet-beta.solana.com"):
    try:
        client=AsyncClient(rpc)
        mint_key=Pubkey.from_string(mint)

        seeds=[b"metadata", bytes(METADATA_PROGRAM), bytes(mint_key)]
        pda, _ = Pubkey.find_program_address(seeds, METADATA_PROGRAM)

        resp=await client.send(GetAccountInfo(pda, encoding="base64"))
        await client.close()

        val=resp.value
        if val is None: return None

        raw=base64.b64decode(val.data[0])
        i=raw.find(b'{"name"')
        if i==-1: return None
        return json.loads(raw[i:].decode("utf-8","ignore"))
    except:
        return None
