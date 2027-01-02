from pathlib import Path
import json, html
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"generated"
MOD=ROOT/"products/modules"
PROD=ROOT/"products/production"

ENGINE_GROUPS={
 "calculator":"calculator","engineering":"calculator",
 "text":"text","nlp":"text","knowledge":"text",
 "seo":"seo","marketing":"seo",
 "data":"data","files":"data",
 "draw":"visual","pixel":"visual","visual":"visual",
 "game":"game","quiz":"planner","productivity":"planner","time":"planner",
 "research":"research","quality":"research",
 "ai":"package","creator":"package","media":"package","commerce":"package",
 "quantum":"quantum","access":"planner","nature":"package"
}

def page(p):
    e=p["engine"]; g=ENGINE_GROUPS.get(e,"package")
    pid=p["id"]
    data=json.dumps({k:p.get(k) for k in ["id","name","category","engine","price_inr","offer_price_inr","offer","description","guarantee","packing","qc_code","gate_no","dispatch_no","asset"]},ensure_ascii=False)
    tool={
      "calculator":'<input id="a" type="number" value="10"><input id="b" type="number" value="5"><select id="op"><option>+</option><option>-</option><option>*</option><option>/</option><option>%</option></select><button onclick="runCalc()">Run calculator</button>',
      "text":'<textarea id="tx" rows="8" placeholder="Enter text / language material"></textarea><button onclick="runText()">Analyze NLP</button>',
      "seo":'<input id="st" placeholder="Title"><textarea id="sd" rows="5" placeholder="Description"></textarea><button onclick="runSeo()">Build SEO package</button>',
      "data":'<textarea id="jx" rows="8" placeholder="Paste JSON here (max 1 MB)"></textarea><button onclick="runData()">Validate JSON</button>',
      "visual":'<textarea id="vb" rows="7" placeholder="Visual brief"></textarea><button onclick="runVisual()">Build visual specification</button>',
      "game":'<button onclick="newGame()">New game</button><div id="board"></div>',
      "planner":'<input id="topic" placeholder="Topic / task"><textarea id="notes" rows="6"></textarea><button onclick="runPlan()">Build plan</button>',
      "research":'<input id="claim" placeholder="Research question / claim"><input id="source" placeholder="Source"><textarea id="evidence" rows="6" placeholder="Evidence"></textarea><button onclick="runResearch()">Build research/QC record</button>',
      "package":'<textarea id="brief" rows="8" placeholder="Production brief"></textarea><button onclick="runPackage()">Build production package</button>',
      "quantum":'<select id="gate"><option>H</option><option>X</option><option>Z</option><option>CNOT</option></select><button onclick="runQuantum()">Run quantum-inspired classical simulation</button>'
    }[g]
    script=f"""
const P={data};
const out=x=>document.getElementById('out').textContent=JSON.stringify(x,null,2);
const passport=()=>({{product_id:P.id,qc_code:P.qc_code,gate_no:P.gate_no,dispatch_no:P.dispatch_no,price_inr:P.price_inr,offer_price_inr:P.offer_price_inr}});
function runCalc(){{let a=+aEl.value,b=+bEl.value,o=op.value;let r=o==='+'?a+b:o==='-'?a-b:o==='*'?a*b:o==='/'?(b?a/b:'DIV0'):a%b;out({{type:'CALCULATION',...passport(),a,b,operation:o,result:r,status:'PRODUCED'}})}}
function runText(){{let t=tx.value;out({{type:'NLP_ANALYSIS',...passport(),characters:t.length,words:(t.match(/\\S+/g)||[]).length,lines:t.split(/\\n/).length,status:'PRODUCED'}})}}
function runSeo(){{out({{type:'SEO_PACKAGE',...passport(),title:st.value,description:sd.value.slice(0,160),status:'PRODUCED'}})}}
function runData(){{
  const raw=jx.value;
  if(raw.length>1000000){{out({{type:'JSON_VALIDATION',...passport(),valid:false,status:'INVALID',error:'Input exceeds the 1,000,000 character limit'}});return}}
  if(!raw.trim()){{out({{type:'JSON_VALIDATION',...passport(),valid:false,status:'INVALID',error:'Enter JSON data',line:1,column:1}});return}}
  try{{
    const value=JSON.parse(raw);
    const formatted=JSON.stringify(value,null,2);
    const summary=Array.isArray(value)?{{root_type:'array',items:value.length}}:value!==null&&typeof value==='object'?{{root_type:'object',keys:Object.keys(value).length}}:{{root_type:value===null?'null':typeof value}};
    const truncated=formatted.length>60000;
    out({{type:'JSON_VALIDATION',...passport(),valid:true,status:'VALID',...summary,formatted_json:truncated?formatted.slice(0,60000)+'\\n...[preview truncated]':formatted,preview_truncated:truncated}});
  }}catch(e){{
    const match=String(e.message).match(/position\\s+(\\d+)/i);
    const pos=match?Math.min(Number(match[1]),raw.length):null;
    const before=pos===null?null:raw.slice(0,pos);
    const line=before===null?null:(before.match(/\\n/g)||[]).length+1;
    const column=before===null?null:pos-(before.lastIndexOf('\\n')+1)+1;
    out({{type:'JSON_VALIDATION',...passport(),valid:false,status:'INVALID',error:e.message,line,column}});
  }}
}}
function runVisual(){{out({{type:'VISUAL_PRODUCTION_SPEC',...passport(),brief:vb.value,stages:['concept','layout','asset-list','export-spec'],status:'PRODUCED'}})}}
function runPlan(){{out({{type:'PRODUCTIVITY_OUTPUT',...passport(),topic:topic.value,notes:notes.value,stages:['objective','steps','output','QC','archive'],status:'PRODUCED'}})}}
function runResearch(){{out({{type:'RESEARCH_QC_RECORD',...passport(),claim:claim.value,source:source.value,evidence:evidence.value,verification:'DOWNSTREAM',status:'PRODUCED'}})}}
function runPackage(){{out({{type:'PRODUCTION_PACKAGE',...passport(),brief:brief.value,stages:['produce','package','QC','gate','dispatch'],status:'PRODUCED'}})}}
function runQuantum(){{out({{type:'QUANTUM_INSPIRED_CLASSICAL_SIMULATION',...passport(),gate:gate.value,hardware:'NONE',status:'PRODUCED'}})}}
let B=[];
function newGame(){{B=Array(9).fill('');board.innerHTML=B.map((_,i)=>'<button style="width:70px;height:70px;font-size:25px" onclick="move('+i+')"></button>').join('')}}
function move(i){{if(B[i])return;B[i]='X';let e=B.findIndex(x=>!x);if(e>=0)B[e]='O';[...board.children].forEach((b,j)=>b.textContent=B[j]);out({{type:'GAME_OUTPUT',...passport(),board:B,status:'PRODUCED'}})}}
const aEl=document.getElementById('a'),bEl=document.getElementById('b'),op=document.getElementById('op');
"""
    return f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(p['name'])}</title><meta name="description" content="{html.escape(p['description'])}"><style>body{{margin:0;background:#070b12;color:#eef5f8;font:16px system-ui;line-height:1.5}}main{{max-width:1050px;margin:auto;padding:20px 14px 70px}}section{{background:#101923;border:1px solid #354858;border-radius:18px;padding:18px;margin:12px 0}}h1,h2{{color:#ffd84a}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:9px}}.metric{{background:#081019;padding:12px;border-radius:10px}}.price{{font-size:1.5rem;font-weight:900;color:#ffd84a}}.offer{{color:#6ee7b7;font-weight:800}}input,textarea,select{{width:100%;box-sizing:border-box;padding:10px;margin:5px 0 10px;background:#081019;color:#fff;border:1px solid #405466;border-radius:8px}}button,a{{padding:10px 13px;border:0;border-radius:8px;background:#ffd84a;color:#101010;font-weight:800;cursor:pointer;text-decoration:none;display:inline-block}}pre{{white-space:pre-wrap;background:#060b10;padding:12px;border-radius:8px;overflow:auto}}.tag{{color:#5ee7ff}}.product-visual{{margin:0 0 18px;border:1px solid #405466;border-radius:16px;overflow:hidden;background:#050910}}.product-visual img{{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}}</style></head><body><main>
<section><span class="tag">SHIRMANI DIGITAL PRODUCT • {html.escape(p['category'])}</span><div class="product-visual"><img src="../visuals/{pid.lower()}.svg" alt="{html.escape(p['name'])} — unique SHIRMANI 4K product identity" width="3840" height="2160" loading="eager"></div><h1>꙰ {html.escape(p['name'])}</h1><p>{html.escape(p['description'])}</p><div class="grid"><div class="metric"><small>Product ID</small><br><b>{pid}</b></div><div class="metric"><small>Engine</small><br><b>{html.escape(e)}</b></div><div class="metric"><small>Base price</small><br><b>₹{p['price_inr']}</b></div><div class="metric"><small>Offer price</small><br><b>₹{p['offer_price_inr']}</b><br><span class="offer">{html.escape(p['offer'])}</span></div></div></section>
<section><h2>QC Passport / QR Gate</h2><div class="grid"><div class="metric">QC Code<br><b>{p['qc_code']}</b></div><div class="metric">Gate No.<br><b>{p['gate_no']}</b></div><div class="metric">Dispatch<br><b>{p['dispatch_no']}</b></div><div class="metric">Packing<br><b>{html.escape(p['packing'])}</b></div></div><p>Guarantee: {html.escape(p['guarantee'])}</p><div id="qr"></div></section>
<section><h2>🎬 Product Demo Video</h2><p>इस product/family को कैसे चलाना है और कहाँ उपयोग करना है, उसका customer-facing demo route:</p><p><a href="../product-demo.html?id={pid}">▶ Open Demo Video / Usage Guide</a></p><p class="muted">यदि family video अभी materialize नहीं हुआ है, demo page interactive usage guide दिखाएगा।</p></section><section><h2>Working Production Module</h2>{tool}<pre id="out">Ready for production.</pre></section>
<section><h2>Commercial / Sale State</h2><p><b>CATALOG READY</b> · Price ₹{p['offer_price_inr']} · Offer {html.escape(p['offer'])} · Dispatch remains <b>NO</b> until downstream QC/dispatch gate.</p><a href="../production-launch-center.html?id={pid}">Open Production Launch Center</a> <a href="../../products.html">All Products / Showroom</a></section>
</main><script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script><script>new QRCode(document.getElementById('qr'),{{text:location.href+'|{html.escape(p['qc_code'])}|{html.escape(p['gate_no'])}|DISPATCH:NO|PRICE:{p['offer_price_inr']}',width:150,height:150}});{script}</script></body></html>"""

def main():
    OUT.mkdir(exist_ok=True); MOD.mkdir(parents=True,exist_ok=True); PROD.mkdir(parents=True,exist_ok=True)
    catalog=json.loads((OUT/"1000-digital-products.json").read_text(encoding="utf-8"))
    for engine,family in [(x["id"],x["label"]) for x in catalog["family_definitions"]]:
        (MOD/(engine+".html")).write_text("<!doctype html><meta charset='utf-8'><meta http-equiv='refresh' content='0;url=../production-launch-center.html'>",encoding="utf-8")
    created=0
    with (OUT/"PRODUCT-PASSPORTS.jsonl").open("w",encoding="utf-8") as f:
        for p in catalog["products"]:
            p["status"]="READY_FOR_QC"
            p["commercial_status"]="CATALOG_READY"
            p["production_state"]="PRODUCED"
            p["asset_exists"]=True
            target=PROD/(p["id"].lower()+".html")
            target.write_text(page(p),encoding="utf-8")
            f.write(json.dumps({k:p.get(k) for k in ["id","name","category","engine","module","asset","price_inr","offer_price_inr","offer","description","guarantee","packing","qc_code","gate_no","dispatch_no","status","qr_payload"]},ensure_ascii=False)+"\n")
            created+=1
    (OUT/"1000-digital-products.json").write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    status={"strategy":"CONCRETE_PRODUCT_ASSET_PRODUCTION","concrete_product_mvp":len(catalog["products"]),"catalog_products":len(catalog["products"]),"concrete_product_assets":created,"family_modules":len(catalog["family_definitions"]),"public_showroom":"products.html","product_launch_center":"products/production-launch-center.html","passport":"generated/PRODUCT-PASSPORTS.jsonl","state":"READY_FOR_QC","dispatch":"NO","verification":"DOWNSTREAM"}
    (OUT/"real-product-factory-status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
