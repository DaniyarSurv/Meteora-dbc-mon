import re

TEAM_KEYWORDS=[
"team vitality","team spirit","team falcons","mouz","g2","furia","pain","the mongolz",
"aurora","navi","natus vincere","astralis","3dmax","team liquid","mibr","passion ua",
"tyloo","faze","gamer legion","nip","ninjas","pyjamas","b8","parivision","fnatic",
"legacy","imperial","m80","nrg","fluxo","red canids","lynn vision","the huns",
"flyquest","rare atom"
]

def normalize(t):
    if not t: return ""
    return re.sub(r"[^a-z0-9]","",t.lower())

def ticker_matches(t):
    t=normalize(t)
    for kw in TEAM_KEYWORDS:
        if normalize(kw) in t:
            return True,kw
    return False,""

MINT_SUFFIXES=["draft","drafted","draftcs2","cs2draft","draftedcs2","cs2drafted"]

def mint_suffix_matches(mint):
    if not mint: return False,""
    m=mint.lower()
    for s in MINT_SUFFIXES:
        if m.endswith(s):
            return True,s
    return False,""
