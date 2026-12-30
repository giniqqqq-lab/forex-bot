import os,urllib.request,urllib.parse,json,time
TOKEN=os.environ["TELEGRAM_TOKEN"]
CHAT_ID="7650090897"
pairs={"EURUSD":"EURUSD=X","GBPUSD":"GBPUSD=X","USDJPY":"JPY=X","AUDUSD":"AUDUSD=X","GBPJPY":"GBPJPY=X","USDCAD":"CAD=X","USDCHF":"CHF=X","NZDUSD":"NZDUSD=X","EURGBP":"EURGBP=X","EURJPY":"EURJPY=X","AUDJPY":"AUDJPY=X","EURCHF":"EURCHF=X"}
def send(m):
 u="https://api.telegram.org/bot"+TOKEN+"/sendMessage?"+urllib.parse.urlencode({"chat_id":CHAT_ID,"text":m})
 urllib.request.urlopen(u,timeout=10)
def get(s):
 u="https://query1.finance.yahoo.com/v8/finance/chart/"+urllib.parse.quote(s)+"?interval=5m&range=1d"
 r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
 d=json.load(urllib.request.urlopen(r,timeout=10))["chart"]["result"][0]
 q=d["indicators"]["quote"][0]
 return [(d["timestamp"][i],q["open"][i],q["high"][i],q["low"][i],q["close"][i]) for i in range(len(q["close"])) if q["close"][i]]
if os.getenv("TEST")=="1":
 send("البوت اشتغل على السيرفر، يراقب 12 زوج")
for name,sym in pairs.items():
 try:
  rows=get(sym)
  if len(rows)<62: continue
  box=rows[-12:-2]
  last=rows[-2]
  small=all(abs(x[4]-x[1])/x[4]<0.0008 for x in box)
  hi=max(x[2] for x in box)
  lo=min(x[3] for x in box)
  age=time.time()-last[0]
  print(name,last[4],small,hi,lo,age)
  if small and 300<age<900:
   if last[4]>hi: send(name+" شراء محتمل، كسر لفوق "+str(last[4]))
   if last[4]<lo: send(name+" بيع محتمل، كسر لتحت "+str(last[4]))
 except Exception as e:
  print(name,e)
