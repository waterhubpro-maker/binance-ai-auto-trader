import json, urllib.request, urllib.parse
from datetime import datetime, timezone
BASE="https://api.binance.com"; PAIR="BTCUSDT"; STATE="state.json"
def api(path,params):
 u=BASE+path+"?"+urllib.parse.urlencode(params)
 with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20) as r:return json.loads(r.read())
def ema(v,p):
 k=2/(p+1); x=sum(v[:p])/p
 for n in v[p:]: x=n*k+x*(1-k)
 return x
def rsi(v,p=14):
 d=[v[i]-v[i-1] for i in range(1,len(v))][-p:]; g=sum(max(x,0) for x in d)/p; l=sum(max(-x,0) for x in d)/p
 return 100 if l==0 else 100-100/(1+g/l)
def main():
 try:
  with open(STATE) as f:s=json.load(f)
 except: s={"balance":10.0,"realized_pnl":0.0,"position":None,"trades":[]}
 price=float(api("/api/v3/ticker/price",{"symbol":PAIR})["price"])
 a=api("/api/v3/klines",{"symbol":PAIR,"interval":"15m","limit":220}); b=api("/api/v3/klines",{"symbol":PAIR,"interval":"1h","limit":220})
 c=[float(x[4]) for x in a]; h=[float(x[4]) for x in b]; vol=[float(x[5]) for x in a]
 e50,e200=ema(c,50),ema(c,200); h50,h200=ema(h,50),ema(h,200); rv=rsi(c)
 vok=vol[-1]>sum(vol[-21:-1])/20; sig="WAIT"; reason="No confirmed setup"
 if h50>h200 and e50>e200 and 50<=rv<=68 and vok:sig="BUY";reason="Bullish 15m/1h trend, RSI and volume"
 elif e50<e200 and rv<50:sig="EXIT";reason="Bearish 15m trend / momentum"
 now=datetime.now(timezone.utc).isoformat(timespec="seconds"); pos=s.get("position")
 if pos:
  change=(price-pos["entry"])/pos["entry"]
  if change<=-.015 or change>=.03 or sig=="EXIT":
   pnl=(price-pos["entry"])*pos["qty"];s["balance"]+=pos["qty"]*price;s["realized_pnl"]+=pnl
   s["trades"].append({"time":now,"pair":PAIR,"side":"SELL","price":price,"pnl":round(pnl,6),"reason":"Stop loss" if change<=-.015 else "Take profit" if change>=.03 else reason});s["position"]=None
 elif sig=="BUY" and s["balance"]>=5:
  spend=s["balance"]*.20;s["balance"]-=spend;s["position"]={"entry":price,"qty":spend/price,"pair":PAIR,"opened_at":now}
  s["trades"].append({"time":now,"pair":PAIR,"side":"BUY","price":price,"pnl":None,"reason":reason})
 s["trades"]=s["trades"][-100:];s["last_scan"]={"time":now,"pair":PAIR,"price":price,"signal":sig,"rsi14":round(rv,2),"ema50_15m":round(e50,6),"ema200_15m":round(e200,6),"ema50_1h":round(h50,6),"ema200_1h":round(h200,6),"volume_confirmed":vok,"reason":reason}
 with open(STATE,"w") as f:json.dump(s,f,indent=2)
 print(json.dumps(s["last_scan"],indent=2));print("Paper balance",round(s["balance"],4),"Realized P/L",round(s["realized_pnl"],4))
if __name__=="__main__":main()
