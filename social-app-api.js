(() => {
"use strict";
const API=(window.SHIRMANI_AUTH_API_BASE||"https://shirmani-social-api-node.onrender.com").trim().replace(/\\/$/,"");
let token=null,account=null,profile=null,remotePosts=[];
const $=id=>document.getElementById(id);
const esc=value=>String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const authStatus=message=>{$("memberAuthStatus").textContent=message};
async function request(path,options={}) {
 const headers={"Accept":"application/json",...(options.body?{"Content-Type":"application/json"}:{}),...(token?{"Authorization":"Bearer "+token}:{})};
 const response=await fetch(API+path,{...options,headers,credentials:"omit",cache:"no-store"});
 const payload=await response.json().catch(()=>({}));
 if(!response.ok) throw new Error(typeof payload.error==="string"?payload.error:"HTTP_"+response.status);
 return payload;
}
function renderRemoteFeed() {
 const feed=$("feed");
 if(!remotePosts.length){feed.innerHTML='<p class="small">API feed में अभी कोई सार्वजनिक post नहीं है। अपना post प्रकाशित करने के लिए login करें।</p>';return;}
 feed.innerHTML=remotePosts.map(post=>'<article class="post"><div class="meta">'+esc(post.display_name||"सदस्य")+' · '+esc(post.type||"विचार")+' · '+esc(post.created_at?new Date(post.created_at).toLocaleString():"")+'</div><p>'+esc(post.text).replace(/\\n/g,"<br>")+'</p></article>').join("");
}
async function refreshFeed() {
 try {const data=await request("/v1/feed");remotePosts=Array.isArray(data.items)?data.items:[];renderRemoteFeed();}
 catch(error){$("feed").innerHTML='<p class="small">सार्वजनिक API feed अभी उपलब्ध नहीं: '+esc(error.message)+'. Local draft data को सार्वजनिक feed नहीं माना जाएगा।</p>';}
}
function setAuthUI(isLoggedIn) {
 $("memberAuthForm").hidden=isLoggedIn;
 $("memberLogout").hidden=!isLoggedIn;
 $("memberAuthStatus").textContent=isLoggedIn?"Login: "+(account?.email||"सदस्य")+" · API session इस tab की memory में सक्रिय है।":"अभी login नहीं है।";
 $("memberAuthBox").querySelector("h3").textContent=isLoggedIn?"सदस्य Session":"सदस्य Login / Signup";
}
$("memberAuthMode").addEventListener("change",()=>{
 const signup=$("memberAuthMode").value==="signup";
 $("memberNameWrap").hidden=!signup;
 $("memberAuthName").required=signup;
 $("memberAuthPassword").autocomplete=signup?"new-password":"current-password";
 $("memberAuthSubmit").textContent=signup?"Signup":"Login";
});
$("memberAuthForm").addEventListener("submit",async event=>{
 event.preventDefault();
 const signup=$("memberAuthMode").value==="signup";
 const email=$("memberAuthEmail").value.trim(),password=$("memberAuthPassword").value;
 if(signup&&password.length<12){authStatus("Signup के लिए कम से कम 12 characters का password आवश्यक है।");return;}
 $("memberAuthSubmit").disabled=true;authStatus("API से संपर्क हो रहा है…");
 try {
  const data=await request(signup?"/v1/auth/register":"/v1/auth/login",{method:"POST",body:JSON.stringify(signup?{display_name:$("memberAuthName").value.trim(),email,password}:{email,password})});
  if(typeof data.token!=="string"||!data.account?.id)throw new Error("AUTH_RESPONSE_INCOMPLETE");
  token=data.token;account=data.account;
  profile=data.profile||await request("/v1/profile/"+encodeURIComponent(account.id));
  $("displayName").value=profile.display_name||"";
  $("bio").value=profile.bio||"";
  $("language").value=profile.language||"हिंदी";
  setAuthUI(true);authStatus("सदस्य login सफल। Public feed और profile API से जुड़े हैं।");
 } catch(error) {token=null;account=null;profile=null;authStatus("Login/Signup पूरा नहीं हुआ: "+error.message+". API, database, JWT और CORS status जाँचें।");}
 finally {$("memberAuthSubmit").disabled=false;}
});
$("memberLogout").addEventListener("click",()=>{
 token=null;account=null;profile=null;$("memberAuthForm").reset();$("memberAuthMode").value="login";$("memberNameWrap").hidden=true;$("memberAuthName").required=false;$("memberAuthPassword").autocomplete="current-password";$("memberAuthSubmit").textContent="Login";setAuthUI(false);refreshFeed();
});
$("postForm").addEventListener("submit",async event=>{
 event.preventDefault();event.stopImmediatePropagation();
 if(!token||!account){status("Public post करने से पहले सदस्य Login करें।");return;}
 const text=$("postText").value.trim();if(!text)return;
 const button=$("postForm").querySelector('button[type="submit"]');button.disabled=true;status("Post API में भेजी जा रही है…");
 try {await request("/v1/posts",{method:"POST",body:JSON.stringify({text,type:$("postType").value})});$("postText").value="";await refreshFeed();showTab("home");status("Post API में प्रकाशित हुई।");}
 catch(error){status("Post प्रकाशित नहीं हुई: "+error.message);}
 finally{button.disabled=false;}
},true);
$("profileForm").addEventListener("submit",async event=>{
 event.preventDefault();event.stopImmediatePropagation();
 if(!token||!account){status("Profile API में update करने के लिए Login करें।");return;}
 const button=$("profileForm").querySelector('button[type="submit"]');button.disabled=true;status("Profile API में update हो रही है…");
 try {profile=await request("/v1/profile/"+encodeURIComponent(account.id),{method:"PATCH",body:JSON.stringify({display_name:$("displayName").value.trim(),bio:$("bio").value.trim(),language:$("language").value})});status("Profile API में update हुई।");}
 catch(error){status("Profile update नहीं हुई: "+error.message);}
 finally{button.disabled=false;}
},true);
refreshFeed();
})();
