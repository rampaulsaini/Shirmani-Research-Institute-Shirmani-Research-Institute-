from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parents[1]
GEN=ROOT/"generated"; OUT=ROOT/"products/production"
ENG={"calculator":"calculator","engineering":"calculator","text":"text","nlp":"text","knowledge":"text","seo":"seo","marketing":"seo","data":"data","files":"data","draw":"visual","pixel":"visual","visual":"visual","game":"game","quiz":"planner","productivity":"planner","time":"planner","research":"research","quality":"research","ai":"package","creator":"package","media":"package","commerce":"package","quantum":"quantum","access":"planner","nature":"package"}
TOOLS={
"calculator":'<input id=a type=number value=10><input id=b type=number value=5><select id=o><option>+</option><option>-</option><option>*</option><option>/</option><option>%</option></select><button onclick="run()">Run</button>',
"text":'<textarea id=x rows=8 placeholder="Text"></textarea><button onclick="run()">Analyze</button>',
"seo":'<input id=x placeholder="Title"><textarea id=y rows=6 placeholder="Description"></textarea><button onclick="run()">SEO</button>',
"data":'<textarea id=x rows=8 placeholder="JSON or CSV"></textarea><button onclick="run()">Inspect</button>',
"visual":'<textarea id=x rows=8 placeholder="Visual brief"></textarea><button onclick="run()">Build</button>',
"planner":'<input id=x placeholder="Topic"><textarea id=y rows=6 placeholder="Notes"></textarea><button onclick="run()">Plan</button>',
"research":'<input id=x placeholder="Claim"><input id=y placeholder="Source"><textarea id=z rows=6 placeholder="Evidence"></textarea><button onclick="run()">Research/QC</button>',
"package":'<textarea id=x rows=8 placeholder="Production brief"></textarea><button onclick="run()">Package</button>',
"quantum":'<select id=x><option>H</option><option>X</option><option>Z</option><option>CNOT</option></select><button onclick="run()">Simulate</button>',
"game":'<button onclick="run()">New Game</button><div id=b></div>'}
def visual_svg(p):
    """Create a product-specific 3840x2160 16:9 4K-ready pseudo-3D showroom visual."""
    pid=html.escape(str(p.get("id","")), quote=True)
    name=html.escape(str(p.get("name","Digital Product")), quote=True)
    family=html.escape(str(p.get("family",p.get("category","Digital Product"))), quote=True)
    engine=html.escape(str(p.get("engine","product")), quote=True)
    import hashlib
    h=hashlib.sha256(str(p.get("id","")).encode()).hexdigest()
    c1="#"+h[0:6]; c2="#"+h[6:12]; accent="#"+h[12:18]; uid="u"+h[:10]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="3840" height="2160" viewBox="0 0 3840 2160" role="img" aria-labelledby="{uid}t {uid}d">
<title id="{uid}t">{name} — SHIRMANI unique 4K product visual</title>
<desc id="{uid}d">Product-specific visual identity with a dimensional digital-product object, product ID, family and engine.</desc>
<defs>
 <linearGradient id="{uid}bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="{c2}"/><stop offset="1" stop-color="#03060d"/></linearGradient>
 <linearGradient id="{uid}glass" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffffff" stop-opacity=".25"/><stop offset=".45" stop-color="#ffffff" stop-opacity=".07"/><stop offset="1" stop-color="#000000" stop-opacity=".35"/></linearGradient>
 <linearGradient id="{uid}edge" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f7d86a"/><stop offset=".5" stop-color="#67e8f9"/><stop offset="1" stop-color="#72e6aa"/></linearGradient>
 <radialGradient id="{uid}orb"><stop stop-color="{accent}" stop-opacity=".48"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
 <filter id="{uid}shadow"><feDropShadow dx="0" dy="34" stdDeviation="38" flood-opacity=".52"/></filter>
 <filter id="{uid}blur"><feGaussianBlur stdDeviation="42"/></filter>
</defs>
<rect width="3840" height="2160" fill="url(#{uid}bg)"/>
<circle cx="3150" cy="420" r="760" fill="url(#{uid}orb)" filter="url(#{uid}blur)"/>
<circle cx="680" cy="1770" r="520" fill="#67e8f9" opacity=".08" filter="url(#{uid}blur)"/>
<ellipse cx="2020" cy="1790" rx="1420" ry="210" fill="#000" opacity=".55" filter="url(#{uid}blur)"/>
<g filter="url(#{uid}shadow)">
 <path d="M520 1570 L760 650 L2850 470 L3350 1420 L1120 1735 Z" fill="url(#{uid}glass)" stroke="url(#{uid}edge)" stroke-width="14"/>
 <path d="M760 650 L1120 890 L3350 700 L2850 470 Z" fill="#ffffff" opacity=".10" stroke="#ffffff" stroke-opacity=".20" stroke-width="6"/>
 <path d="M1120 890 L1120 1735 L3350 1420 L3350 700 Z" fill="#000000" opacity=".18"/>
 <path d="M860 820 L1010 740 L2860 600 L3160 760 L1280 1010 Z" fill="#ffffff" opacity=".10"/>
 <path d="M900 1190 L2920 920" stroke="#67e8f9" stroke-opacity=".30" stroke-width="20"/>
 <path d="M900 1260 L2700 1010" stroke="#72e6aa" stroke-opacity=".18" stroke-width="12"/>
 <circle cx="2880" cy="1250" r="290" fill="none" stroke="#f7d86a" stroke-opacity=".45" stroke-width="12"/>
 <circle cx="2880" cy="1250" r="195" fill="none" stroke="#67e8f9" stroke-opacity=".30" stroke-width="8"/>
 <circle cx="2880" cy="1250" r="80" fill="{accent}" opacity=".22"/>
</g>
<text x="520" y="310" fill="#67e8f9" font-family="system-ui,sans-serif" font-size="76" font-weight="900" letter-spacing="10">꙰ SHIRMANI SUPREME DIGITAL PRODUCT</text>
<text x="520" y="760" fill="#f8fafc" font-family="system-ui,sans-serif" font-size="132" font-weight="900">{name}</text>
<text x="520" y="900" fill="#72e6aa" font-family="system-ui,sans-serif" font-size="62" font-weight="850">{family} · {engine}</text>
<rect x="520" y="980" width="620" height="118" rx="59" fill="#03060d" opacity=".82" stroke="#f7d86a" stroke-opacity=".55" stroke-width="5"/>
<text x="590" y="1060" fill="#f7d86a" font-family="system-ui,sans-serif" font-size="68" font-weight="900">{pid}</text>
<text x="520" y="1910" fill="#ffffff" opacity=".86" font-family="system-ui,sans-serif" font-size="44" font-weight="700" letter-spacing="3">UNIQUE PRODUCT IDENTITY · DIMENSIONAL 3D-STYLE · 3840×2160 · 16:9 · 4K-READY</text>
</svg>"""

def make(p):
 g=ENG.get(p["engine"],"package"); inp=TOOLS[g]
 data=json.dumps({k:p.get(k) for k in ["id","name","category","engine","price_inr","offer_price_inr","offer","description","guarantee","packing","qc_code","gate_no","dispatch_no"]},ensure_ascii=False)
 js="""function run(){const byId=id=>document.getElementById(id);const val=id=>(byId(id)?.value||'').trim();const base={product_id:P.id,tool_family:P.engine,dispatch:'NO',commercial_status:'NOT_APPROVED',result_state:'DEMO_OUTPUT'};const emit=x=>O({...base,...x});}
"""
 if g=="calculator": js="""function run(){const a=Number(document.getElementById('a').value),b=Number(document.getElementById('b').value),o=document.getElementById('o').value;let r;if(!Number.isFinite(a)||!Number.isFinite(b))return O({error:'Enter two valid finite numbers.'});if((o=='/'||o=='%')&&b===0)return O({error:'Division or remainder by zero is not allowed.'});r=o=='+'?a+b:o=='-'?a-b:o=='*'?a*b:o=='/'?a/b:a%b;O({tool:'calculator',inputs:{a,b,operation:o},result:r,result_state:'DEMO_OUTPUT',dispatch:'NO'})}"""
 if g=="text": js="""function run(){const t=(document.getElementById('x').value||'').replace(/\\r\\n?/g,'\\n');const words=t.trim()?t.trim().split(/\\s+/u):[];O({tool:'text-inspector',character_count:t.length,word_count:words.length,line_count:t?t.split('\\n').length:0,non_empty_lines:t.split('\\n').filter(x=>x.trim()).length,preview:t.slice(0,500),result_state:'DEMO_OUTPUT'})}"""
 if g=="seo": js="""function run(){const title=(document.getElementById('x').value||'').trim(),description=(document.getElementById('y').value||'').trim();const issues=[];if(!title)issues.push('Add a page title.');if(title.length>60)issues.push('Title exceeds the suggested 60-character review threshold.');if(description.length<120)issues.push('Description is shorter than the suggested 120-character review threshold.');if(description.length>160)issues.push('Description exceeds the suggested 160-character review threshold.');O({tool:'metadata-review',title,description,title_characters:title.length,description_characters:description.length,review_notes:issues,important:'These are editorial heuristics, not a search-ranking prediction.',result_state:'DEMO_OUTPUT'})}"""
 if g=="data": js="""function run(){const raw=(document.getElementById('x').value||'').trim();if(!raw)return O({error:'Paste JSON or CSV data first.'});try{const parsed=JSON.parse(raw);const rows=Array.isArray(parsed)?parsed:[parsed];const keys=[...new Set(rows.flatMap(x=>x&&typeof x==='object'?Object.keys(x):[]))];return O({format:'JSON',valid:true,record_count:rows.length,object_fields:keys,preview:rows.slice(0,3),result_state:'DEMO_OUTPUT'})}catch(e){const lines=raw.split(/\\r?\\n/);const delimiter=(lines[0].match(/;/g)||[]).length>(lines[0].match(/,/g)||[]).length?';':',';const counts=lines.filter(x=>x.trim()).map(x=>x.split(delimiter).length);const expected=counts[0]||0;const inconsistent=counts.map((n,i)=>n===expected?null:{line:i+1,columns:n}).filter(Boolean);O({format:'CSV_SHAPE_CHECK',valid:inconsistent.length===0,delimiter,non_empty_rows:counts.length,header_columns:expected,inconsistent_rows:inconsistent.slice(0,30),note:'Basic delimiter/column-count check only; quoted CSV fields are not fully parsed.',result_state:'DEMO_OUTPUT'})}}"""
 if g=="visual": js="""function run(){const brief=(document.getElementById('x').value||'').trim();if(!brief)return O({error:'Describe the visual you need.'});O({deliverable:'Visual design brief',brief,sections:['Purpose and audience','Main subject','Composition and hierarchy','Style and mood','Colour direction','Dimensions and format','Accessibility and text legibility','Rights and source assets'],missing_input_review:['Target platform','Required dimensions','Brand assets and usage rights'],result_state:'DRAFT_ONLY'})}"""
 if g=="planner": js="""function run(){const topic=(document.getElementById('x').value||'').trim(),notes=(document.getElementById('y').value||'').trim();if(!topic)return O({error:'Enter a topic or task.'});O({task:topic,provided_notes:notes,working_plan:[{step:1,action:'Define the required outcome and acceptance criteria'},{step:2,action:'List inputs, owner and constraints'},{step:3,action:'Complete the smallest useful work unit'},{step:4,action:'Review result against acceptance criteria'},{step:5,action:'Record open issues and next action'}],result_state:'DRAFT_TEMPLATE',note:'This is a reusable planning scaffold, not completed work.'})}"""
 if g=="research": js="""function run(){const claim=(document.getElementById('x').value||'').trim(),source=(document.getElementById('y').value||'').trim(),evidence=(document.getElementById('z').value||'').trim();if(!claim)return O({error:'Enter a claim or research question.'});O({claim,source:source||'NOT PROVIDED',evidence:evidence||'NOT PROVIDED',verification_status:'UNVERIFIED',review_checklist:['Check source identity and publication date','Confirm the source directly supports the claim','Record contrary evidence','Separate observation from inference','Check whether the evidence is current'],result_state:'EVIDENCE_RECORD_DRAFT',note:'No web research or independent fact-checking is performed by this local tool.'})}"""
 if g=="package": js="""function run(){const brief=(document.getElementById('x').value||'').trim();if(!brief)return O({error:'Enter the deliverable brief.'});O({brief,delivery_pack:['Scope and exclusions','Inputs received','Work completed','Output files and formats','Known limitations','Customer review instructions','Acceptance and support record'],commercial_state:'NOT_APPROVED',payment_state:'NOT_CONNECTED',dispatch:'NO',result_state:'DRAFT_ONLY'})}"""
 if g=="quantum": js="""function run(){O({selected_gate:document.getElementById('x').value,operation:'Gate selection recorded only',simulation_performed:false,quantum_hardware_connected:false,result_state:'DEMO_ONLY',note:'This page does not run a quantum circuit simulator.'})}"""
 if g=="game": js="""function run(){const b=document.getElementById('b');if(b)b.textContent='This is a UI placeholder only; no playable game logic is implemented.';O({tool:'game-placeholder',playable:false,result_state:'DEMO_ONLY'})}"""
 return f"""<!doctype html><html lang=hi><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{html.escape(p['name'])}</title><style>body{{margin:0;background:#071018;color:#eef5f8;font:16px system-ui}}main{{max-width:1000px;margin:auto;padding:20px}}section{{background:#101923;border:1px solid #405466;border-radius:16px;padding:18px;margin:12px 0}}h1,h2{{color:#ffd84a}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px}}.m{{background:#081019;padding:12px;border-radius:9px}}input,textarea,select{{width:100%;box-sizing:border-box;padding:10px;margin:5px 0 10px;background:#081019;color:#fff;border:1px solid #405466;border-radius:8px}}button,a{{padding:10px 13px;border:0;border-radius:8px;background:#ffd84a;color:#111;font-weight:800;text-decoration:none;display:inline-block}}pre{{white-space:pre-wrap;background:#060b10;padding:12px}}</style><main><section style='padding:0;overflow:hidden'><div>{visual_svg(p)}</div></section><section><h1>꙰ {html.escape(p['name'])}</h1><p>{html.escape(p['description'])}</p><div class=grid><div class=m>Category<br><b>{html.escape(p['category'])}</b></div><div class=m>Commercial status<br><b>NOT APPROVED · DEMO ONLY</b></div><div class=m>Offer<br><b>{html.escape(p['offer'])}</b></div><div class=m>Product ID<br><b>{p['id']}</b></div></div></section><section><h2>QC Passport / QR Gate</h2><div class=grid><div class=m>QC<br><b>{p['qc_code']}</b></div><div class=m>Gate<br><b>{p['gate_no']}</b></div><div class=m>Dispatch<br><b>{p['dispatch_no']}</b></div><div class=m>Packing<br><b>{html.escape(p['packing'])}</b></div></div><p>Commercial terms, price, discount, guarantee and delivery are not approved. This browser module is a demonstration only; no order or dispatch is available.</p><div id=qr></div></section><section><h2>Working Product Module</h2>{inp}<pre id=out>Ready.</pre></section><section><h2>Showroom</h2><a href="../../products.html">All products</a> <a href="../production-launch-center.html?id={p['id']}">Launch Center</a></section></main><script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script><script>const out=document.getElementById('out');const P={data};const O=x=>out.textContent=JSON.stringify(x,null,2);new QRCode(document.getElementById('qr'),{{text:location.href+'|QC:{p['qc_code']}|GATE:{p['gate_no']}|DISPATCH:NO|PRICE:{p['offer_price_inr']}',width:150,height:150}});{js}</script></html>"""
def main():
 c=json.loads((GEN/"1000-digital-products.json").read_text(encoding="utf-8")); OUT.mkdir(parents=True,exist_ok=True)
 for p in c["products"]:(OUT/(p["id"].lower()+".html")).write_text(make(p),encoding="utf-8")
 s={"product_assets":len(c["products"]),"asset_directory":"products/production/","showroom":"products.html","state":"READY_FOR_QC","dispatch":"NO","principle":"Every catalog identity has a concrete browser product asset; QC/dispatch remain downstream."}
 (GEN/"concrete-product-asset-status.json").write_text(json.dumps(s,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":main()
