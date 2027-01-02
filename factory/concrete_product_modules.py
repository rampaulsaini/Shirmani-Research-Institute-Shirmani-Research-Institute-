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
 "ai":"prompt","creator":"package","media":"package","commerce":"quote",
 "quantum":"quantum","access":"planner","nature":"package"
}

def page(p):
    e=p["engine"]; g=ENGINE_GROUPS.get(e,"package")
    pid=p["id"]
    data=json.dumps({k:p.get(k) for k in ["id","name","category","engine","description","qc_code","gate_no","dispatch_no","asset"]},ensure_ascii=False)
    tool={
      "calculator":'<input id="a" type="number" value="10"><input id="b" type="number" value="5"><select id="op"><option>+</option><option>-</option><option>*</option><option>/</option><option>%</option></select><button onclick="runCalc()">Run calculator</button>',
      "text":'<textarea id="tx" rows="8" placeholder="Enter text / language material"></textarea><button onclick="runText()">Analyze NLP</button>',
      "seo":'<input id="st" placeholder="Title"><textarea id="sd" rows="5" placeholder="Description"></textarea><button onclick="runSeo()">Build SEO package</button>',
      "data":'<textarea id="jx" rows="8" placeholder="JSON or CSV"></textarea><button onclick="runData()">Inspect data</button>',
      "visual":'<textarea id="vb" rows="7" placeholder="Visual brief"></textarea><button onclick="runVisual()">Build visual specification</button>',
      "game":'<button onclick="newGame()">New game</button><div id="board"></div>',
      "planner":'<input id="topic" placeholder="Topic / task"><textarea id="notes" rows="6"></textarea><button onclick="runPlan()">Build plan</button>',
      "research":'<input id="claim" placeholder="Research question / claim"><input id="source" placeholder="Source"><textarea id="evidence" rows="6" placeholder="Evidence"></textarea><button onclick="runResearch()">Build research/QC record</button>',
      "package":'<textarea id="brief" rows="8" placeholder="Production brief"></textarea><button onclick="runPackage()">Build production package</button>',
      "prompt":'<input id="goal" placeholder="Task / goal"><input id="audience" placeholder="Audience"><textarea id="context" rows="5" placeholder="Context, facts and constraints"></textarea><textarea id="format" rows="4" placeholder="Required output format"></textarea><button onclick="runPrompt()">Build structured prompt</button>',
      "quote":'<label>Line items (one per line: description | quantity | unit price)</label><textarea id="quoteLines" rows="6" placeholder="Website design | 1 | 12000\nMonthly support | 2 | 1500"></textarea><input id="discount" type="number" min="0" max="100" step="0.01" value="0" placeholder="Discount %"><input id="tax" type="number" min="0" max="100" step="0.01" value="0" placeholder="Optional tax %"><select id="currency"><option value="INR">INR — Indian Rupee</option><option value="USD">USD — US Dollar</option><option value="EUR">EUR — Euro</option><option value="GBP">GBP — Pound Sterling</option></select><button onclick="runQuote()">Calculate draft quote</button>',
      "quantum":'<select id="gate"><option>H</option><option>X</option><option>Z</option><option>CNOT</option></select><button onclick="runQuantum()">Record gate selection (demo only)</button>'
    }[g]
    script=f"""
const P={data};
const out=x=>document.getElementById('out').textContent=JSON.stringify(x,null,2);
const passport=()=>({{product_id:P.id,qc_code:P.qc_code,gate_no:P.gate_no,dispatch_no:P.dispatch_no,commercial_status:"NOT_APPROVED_DEMO_ONLY"}});
function runCalc(){{let a=Number(document.getElementById('a').value),b=Number(document.getElementById('b').value),o=document.getElementById('op').value;if(!Number.isFinite(a)||!Number.isFinite(b))return out({{error:'Enter valid finite numbers.'}});if((o==='/'||o==='%')&&b===0)return out({{error:'Division or remainder by zero is not allowed.'}});let r=o==='+'?a+b:o==='-'?a-b:o==='*'?a*b:o==='/'?a/b:a%b;out({{type:'CALCULATION',...passport(),a,b,operation:o,result:r,status:'DEMO_OUTPUT'}})}}
function runText(){{let t=document.getElementById('tx').value.replace(/\r\n?/g,'\n');let words=t.trim()?t.trim().split(/\s+/u):[];out({{type:'TEXT_INSPECTION',...passport(),characters:t.length,words:words.length,lines:t?t.split('\n').length:0,non_empty_lines:t.split('\n').filter(x=>x.trim()).length,preview:t.slice(0,500),status:'DEMO_OUTPUT'}})}}
function runSeo(){{let title=document.getElementById('st').value.trim(),description=document.getElementById('sd').value.trim(),issues=[];if(!title)issues.push('Add a page title.');if(title.length>60)issues.push('Title exceeds the suggested 60-character review threshold.');if(description.length<120)issues.push('Description is shorter than the suggested 120-character review threshold.');if(description.length>160)issues.push('Description exceeds the suggested 160-character review threshold.');out({{type:'SEO_METADATA_REVIEW',...passport(),title,description,title_characters:title.length,description_characters:description.length,review_notes:issues,note:'Editorial heuristics only; no search-ranking prediction.',status:'DEMO_OUTPUT'}})}}
function runData(){{let x=document.getElementById('jx').value.trim();if(!x)return out({{error:'Paste JSON or CSV data first.'}});try{{let v=JSON.parse(x),rows=Array.isArray(v)?v:[v],keys=[...new Set(rows.flatMap(z=>z&&typeof z==='object'?Object.keys(z):[]))];out({{type:'JSON_INSPECTION',...passport(),valid:true,record_count:rows.length,fields:keys,preview:rows.slice(0,3),status:'DEMO_OUTPUT'}})}}catch(e){{let lines=x.split(/\n/).filter(Boolean),counts=lines.map(line=>line.split(',').length),expected=counts[0]||0;out({{type:'CSV_SHAPE_CHECK',...passport(),valid:counts.every(n=>n===expected),rows:lines.length,header_columns:expected,status:'DEMO_OUTPUT',note:'Basic comma/column-count check only; quoted CSV fields are not fully parsed.'}})}}}}
function runVisual(){{out({{type:'VISUAL_PRODUCTION_SPEC',...passport(),brief:document.getElementById('vb').value,stages:['concept','layout','asset-list','export-spec'],status:'DEMO_OUTPUT'}})}}
function runPlan(){{out({{type:'PRODUCTIVITY_OUTPUT',...passport(),topic:document.getElementById('topic').value,notes:document.getElementById('notes').value,stages:['objective','steps','output','QC','archive'],status:'DEMO_OUTPUT'}})}}
function runResearch(){{out({{type:'RESEARCH_EVIDENCE_DRAFT',...passport(),claim:document.getElementById('claim').value,source:document.getElementById('source').value||'NOT PROVIDED',evidence:document.getElementById('evidence').value||'NOT PROVIDED',verification_status:'UNVERIFIED',review_checklist:['Verify source identity and date','Check direct support for the claim','Record contrary evidence','Separate fact from inference'],note:'No web research or independent fact-checking is performed.',status:'DEMO_OUTPUT'}})}}
function runPackage(){{out({{type:'PRODUCTION_PACKAGE',...passport(),brief:document.getElementById('brief').value,stages:['produce','package','QC','gate','dispatch'],status:'DEMO_OUTPUT'}})}}
function runPrompt(){{const goal=document.getElementById('goal').value.trim(),audience=document.getElementById('audience').value.trim(),context=document.getElementById('context').value.trim(),format=document.getElementById('format').value.trim();if(!goal)return out({{error:'Describe the task or goal first.'}});const prompt=['ROLE: Act as a careful assistant for the stated task.','TASK: '+goal,'AUDIENCE: '+(audience||'Ask if unclear'),'CONTEXT AND USER-SUPPLIED FACTS:\n'+(context||'Not provided; do not invent facts.'),'OUTPUT FORMAT: '+(format||'Use clear headings and concise language.'),'QUALITY RULES: Separate facts from assumptions; flag missing information; do not fabricate sources, results, or credentials; state limitations; ask a focused clarification when essential.'].join('\n\n');out({{type:'STRUCTURED_PROMPT_DRAFT',...passport(),prompt,ai_model_connected:false,external_generation:false,verification:'USER_REVIEW_REQUIRED',status:'DEMO_OUTPUT'}})}}
function runQuote(){{const raw=document.getElementById('quoteLines').value.trim(),discount=Number(document.getElementById('discount').value||0),tax=Number(document.getElementById('tax').value||0);if(!raw)return out({{error:'Add at least one line item using description | quantity | unit price.'}});if(!Number.isFinite(discount)||discount<0||discount>100||!Number.isFinite(tax)||tax<0||tax>100)return out({{error:'Discount and tax must each be between 0 and 100.'}});const parsed=raw.split(/\\r?\\n/).map((line,index)=>({{line,index}})).filter(x=>x.line.trim()).map(x=>{{const parts=x.line.split('|').map(v=>v.trim());if(parts.length!==3||!parts[0])return {{error:'Line '+(x.index+1)+' must contain description | quantity | unit price.'}};const quantity=Number(parts[1]),unit_price=Number(parts[2]);if(!Number.isFinite(quantity)||quantity<=0||!Number.isFinite(unit_price)||unit_price<0)return {{error:'Line '+(x.index+1)+' needs a positive quantity and non-negative unit price.'}};return {{description:parts[0],quantity,unit_price,line_total:Math.round(quantity*unit_price*100)/100}};}});const invalid=parsed.find(x=>x.error);if(invalid)return out({{error:invalid.error}});const subtotal=Math.round(parsed.reduce((sum,x)=>sum+x.line_total,0)*100)/100,discount_amount=Math.round(subtotal*discount)/100,taxable_amount=Math.round((subtotal-discount_amount)*100)/100,tax_amount=Math.round(taxable_amount*tax)/100,total=Math.round((taxable_amount+tax_amount)*100)/100;out({{type:'DRAFT_QUOTATION_CALCULATION_NOT_TAX_INVOICE',...passport(),line_items:parsed,subtotal,discount_rate_percent:discount,discount_amount,taxable_amount,tax_rate_percent:tax,tax_amount,total,currency:document.getElementById('currency').value,calculation_order:'line totals → subtotal → discount → illustrative tax → total',tax_treatment:'Illustrative only; confirm applicable tax rules with a qualified professional.',payment_state:'NOT_CONNECTED',dispatch:'NO',status:'DRAFT_ONLY'}})}}
function runQuantum(){{out({{type:'GATE_SELECTION_RECORD',...passport(),selected_gate:document.getElementById('gate').value,simulation_performed:false,quantum_hardware_connected:false,note:'Gate selection only; no quantum circuit simulation is performed.',status:'DEMO_OUTPUT'}})}}
let B=[];
function newGame(){{B=Array(9).fill('');document.getElementById('board').innerHTML=B.map((_,i)=>'<button style="width:70px;height:70px;font-size:25px" onclick="move('+i+')"></button>').join('')}}
function move(i){{if(B[i])return;B[i]='X';let e=B.findIndex(x=>!x);if(e>=0)B[e]='O';[...document.getElementById('board').children].forEach((b,j)=>b.textContent=B[j]);out({{type:'GAME_OUTPUT',...passport(),board:B,status:'DEMO_OUTPUT'}})}}
const aEl=document.getElementById('a'),bEl=document.getElementById('b'),op=document.getElementById('op');
const goalEl=document.getElementById('goal'),audienceEl=document.getElementById('audience'),contextEl=document.getElementById('context'),formatEl=document.getElementById('format');
const quoteLinesEl=document.getElementById('quoteLines'),discountEl=document.getElementById('discount'),taxEl=document.getElementById('tax');
"""
    return f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(p['name'])}</title><meta name="description" content="{html.escape(p['description'])}"><style>body{{margin:0;background:#070b12;color:#eef5f8;font:16px system-ui;line-height:1.5}}main{{max-width:1050px;margin:auto;padding:20px 14px 70px}}section{{background:#101923;border:1px solid #354858;border-radius:18px;padding:18px;margin:12px 0}}h1,h2{{color:#ffd84a}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:9px}}.metric{{background:#081019;padding:12px;border-radius:10px}}.price{{font-size:1.5rem;font-weight:900;color:#ffd84a}}.offer{{color:#6ee7b7;font-weight:800}}input,textarea,select{{width:100%;box-sizing:border-box;padding:10px;margin:5px 0 10px;background:#081019;color:#fff;border:1px solid #405466;border-radius:8px}}button,a{{padding:10px 13px;border:0;border-radius:8px;background:#ffd84a;color:#101010;font-weight:800;cursor:pointer;text-decoration:none;display:inline-block}}pre{{white-space:pre-wrap;background:#060b10;padding:12px;border-radius:8px;overflow:auto}}.tag{{color:#5ee7ff}}.product-visual{{margin:0 0 18px;border:1px solid #405466;border-radius:16px;overflow:hidden;background:#050910}}.product-visual img{{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover}}</style></head><body><main>
<section><span class="tag">SHIRMANI DIGITAL PRODUCT • {html.escape(p['category'])}</span><div class="product-visual"><img src="../visuals/{pid.lower()}.svg" alt="{html.escape(p['name'])} — unique SHIRMANI 4K product identity" width="3840" height="2160" loading="eager"></div><h1>꙰ {html.escape(p['name'])}</h1><p>{html.escape(p['description'])}</p><div class="grid"><div class="metric"><small>Product ID</small><br><b>{pid}</b></div><div class="metric"><small>Engine</small><br><b>{html.escape(e)}</b></div><div class="metric"><small>Commercial readiness</small><br><b>NOT APPROVED · DEMO ONLY</b></div></div></section>
<section><h2>QC Passport / QR Gate</h2><div class="grid"><div class="metric">QC Code<br><b>{p['qc_code']}</b></div><div class="metric">Gate No.<br><b>{p['gate_no']}</b></div><div class="metric">Dispatch<br><b>{p['dispatch_no']}</b></div><div class="metric">Fulfilment<br><b>NOT AVAILABLE</b></div></div><p>Price, discount, guarantee, delivery and customer support terms are not approved.</p><div id="qr"></div></section>
<section><h2>🎬 Product Demo Video</h2><p>इस product/family को कैसे चलाना है और कहाँ उपयोग करना है, उसका customer-facing demo route:</p><p><a href="../product-demo.html?id={pid}">▶ Open Demo Video / Usage Guide</a></p><p class="muted">यदि family video अभी materialize नहीं हुआ है, demo page interactive usage guide दिखाएगा।</p></section><section><h2>Browser Demo Module</h2>{tool}<pre id="out">Ready for demo.</pre></section>
<section><h2>Commercial Readiness</h2><p><b>NOT APPROVED · DEMO ONLY</b> · No order, sale or customer dispatch is available.</p><a href="../production-launch-center.html?id={pid}">Open Production Launch Center</a> <a href="../../products.html">All Products / Showroom</a></section>
</main><script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script><script>new QRCode(document.getElementById('qr'),{{text:location.href+'|{html.escape(p['qc_code'])}|{html.escape(p['gate_no'])}|DISPATCH:NO',width:150,height:150}});{script}</script></body></html>"""

def main():
    OUT.mkdir(exist_ok=True); MOD.mkdir(parents=True,exist_ok=True); PROD.mkdir(parents=True,exist_ok=True)
    catalog=json.loads((OUT/"1000-digital-products.json").read_text(encoding="utf-8"))
    for engine,family in [(x["id"],x["label"]) for x in catalog["family_definitions"]]:
        (MOD/(engine+".html")).write_text("<!doctype html><meta charset='utf-8'><meta http-equiv='refresh' content='0;url=../production-launch-center.html'>",encoding="utf-8")
    created=0
    with (OUT/"PRODUCT-PASSPORTS.jsonl").open("w",encoding="utf-8") as f:
        for p in catalog["products"]:
            p["status"]="BROWSER_DEMO_ASSET"
            p["commercial_status"]="NOT_APPROVED_DEMO_ONLY"
            p["production_state"]="DEMO_OUTPUT"
            p["asset_exists"]=True
            target=PROD/(p["id"].lower()+".html")
            target.write_text(page(p),encoding="utf-8")
            f.write(json.dumps({k:p.get(k) for k in ["id","name","category","engine","module","asset","price_inr","offer_price_inr","offer","description","guarantee","packing","qc_code","gate_no","dispatch_no","status","qr_payload"]},ensure_ascii=False)+"\n")
            created+=1
    (OUT/"1000-digital-products.json").write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    status={"strategy":"BROWSER_DEMO_ASSET_MATERIALIZATION","concrete_product_mvp":0,"catalog_products":len(catalog["products"]),"browser_demo_assets":created,"family_modules":len(catalog["family_definitions"]),"public_showroom":"supreme-marking-hub.html","product_launch_center":"products/production-launch-center.html","passport":"generated/PRODUCT-PASSPORTS.jsonl","state":"DEMO_ONLY_NOT_FOR_SALE","dispatch":"NO","verification":"UNVERIFIED"}
    (OUT/"real-product-factory-status.json").write_text(json.dumps(status,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
