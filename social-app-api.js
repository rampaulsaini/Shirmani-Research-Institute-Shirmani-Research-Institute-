(() => {
"use strict";
const rawAPI=(window.SHIRMANI_AUTH_API_BASE||"https://shirmani-social-api-node.onrender.com").trim();
const API=rawAPI.endsWith("/")?rawAPI.slice(0,-1):rawAPI;
let token=null,account=null,profile=null;
const $=id=>document.getElementById(id);
async function request(path,options={}) {
 const headers={"Accept":"application/json",...(options.body?{"Content-Type":"application/json"}:{}),...(token?{"Authorization":"Bearer "+token}:{})};
 const response=await fetch(API+path,{...options,headers,credentials:"omit",cache:"no-store"});
 const payload=await response.json().catch(()=>({}));
 if(!response.ok) throw new Error(typeof payload.error==="string"?payload.error:"HTTP_"+response.status);
 return payload;
}
function authStatus(message){$("memberAuthStatus").textContent=message;}
function setAuthUI(isLoggedIn) {
 $("memberAuthForm").hidden=isLoggedIn;
 $("memberLogout").hidden=!isLoggedIn;
 $("memberAuthStatus").textContent=isLoggedIn?"Login: "+(account?.email||"सदस्य")+" · Session केवल इस tab की memory में सक्रिय है।":"अभी login नहीं है।";
 $("memberAuthBox").querySelector("h3").textContent=isLoggedIn?"सदस्य Session":"सदस्य Login / Signup";
 $("ownerModerationPanel").hidden=true;
 if(!isLoggedIn){$("pendingPostsList").replaceChildren();$("moderationStatus").textContent="Owner login के बाद ही अनुरोध किया जा सकता है।";}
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
  setAuthUI(true);authStatus("सदस्य login सफल। Profile API से जुड़ी है। Owner access अलग से server द्वारा जाँचा जाएगा।");
  await loadPendingPosts();
 } catch(error) {token=null;account=null;profile=null;authStatus("Login/Signup पूरा नहीं हुआ: "+error.message+". API, database, JWT और CORS status जाँचें।");}
 finally {$("memberAuthSubmit").disabled=false;}
});
$("memberLogout").addEventListener("click",()=>{
 token=null;account=null;profile=null;$("memberAuthForm").reset();$("memberAuthMode").value="login";$("memberNameWrap").hidden=true;$("memberAuthName").required=false;$("memberAuthPassword").autocomplete="current-password";$("memberAuthSubmit").textContent="Login";setAuthUI(false);
});
$("profileForm").addEventListener("submit",async event=>{
 event.preventDefault();event.stopImmediatePropagation();
 if(!token||!account){authStatus("Profile API में update करने के लिए Login करें।");return;}
 const button=$("profileForm").querySelector('button[type="submit"]');button.disabled=true;status("Profile API में update हो रही है…");
 try {profile=await request("/v1/profile/"+encodeURIComponent(account.id),{method:"PATCH",body:JSON.stringify({display_name:$("displayName").value.trim(),bio:$("bio").value.trim(),language:$("language").value})});status("Profile API में update हुई।");}
 catch(error){status("Profile update नहीं हुई: "+error.message);}
 finally{button.disabled=false;}
},true);
function moderationMessage(message){$("moderationStatus").textContent=message;}
function element(tag,content,className){
 const node=document.createElement(tag);
 if(typeof content==="string")node.textContent=content;
 if(className)node.className=className;
 return node;
}
async function loadPendingPosts(){
 if(!token||!account){moderationMessage("पहले Login करें।");return;}
 $("loadPendingPosts").disabled=true;moderationMessage("Server से Owner permission और pending posts जाँची जा रही हैं…");
 try{
  const data=await request("/v1/owner/posts/pending");
  $("ownerModerationPanel").hidden=false;
  const items=Array.isArray(data.items)?data.items:[];
  const list=$("pendingPostsList");list.replaceChildren();
  if(!items.length){list.append(element("p","कोई Pending post नहीं है।","small"));}
  for(const post of items){
   const card=element("article",null,"box");
   card.append(element("h4",post.display_name||"सदस्य"));
   card.append(element("p",post.text||""));
   card.append(element("p",(post.type||"विचार")+" · "+(post.created_at?new Date(post.created_at).toLocaleString():""),"small"));
   const note=element("input");note.type="text";note.maxLength=1000;note.placeholder="वैकल्पिक Moderation note";note.setAttribute("aria-label","Moderation note");
   card.append(note);
   const actions=element("div",null,"row");
   for(const [decision,label] of [["PUBLIC_APPROVED","Approve Public"],["REJECTED","Reject"],["ARCHIVED","Archive"]]){
    const button=element("button",label);button.type="button";
    button.addEventListener("click",async()=>{
     button.disabled=true;
     try{
      const result=await request("/v1/owner/posts/"+encodeURIComponent(post.id)+"/review",{method:"PATCH",body:JSON.stringify({decision,note:note.value})});
      card.replaceChildren(element("p",decision+" · "+(result.public?"अब Public Approved":"निर्णय दर्ज हुआ"),"small"));
      moderationMessage("Moderation decision server पर दर्ज हुआ।");
     }catch(error){moderationMessage("निर्णय दर्ज नहीं हुआ: "+error.message);button.disabled=false;}
    });
    actions.append(button);
   }
   card.append(actions);list.append(card);
  }
  moderationMessage("Server ने Owner access स्वीकार किया। Pending posts: "+items.length+".");
 }catch(error){
  $("ownerModerationPanel").hidden=true;
  $("pendingPostsList").replaceChildren();
  authStatus("सदस्य login सफल है, लेकिन इस account को Owner Moderation access नहीं मिला ("+error.message+")।");
 }finally{$("loadPendingPosts").disabled=false;}
}
$("loadPendingPosts").addEventListener("click",loadPendingPosts);
$("memberAuthStatus").textContent="Account API configured: "+API+". अभी Login नहीं है।";
})();
