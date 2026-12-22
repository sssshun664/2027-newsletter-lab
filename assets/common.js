(()=>{"use strict";
const root=document.documentElement, $=s=>document.querySelector(s);
let theme; try{theme=localStorage.getItem("rdx-theme")}catch{} root.dataset.theme=theme||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light");
const themeButton=$("#theme"); function themeLabel(){if(themeButton){themeButton.textContent=root.dataset.theme==="dark"?"ライト":"ダーク";themeButton.setAttribute("aria-label",root.dataset.theme==="dark"?"ライトモードに切り替える":"ダークモードに切り替える")}}themeLabel();
themeButton?.addEventListener("click",()=>{root.dataset.theme=root.dataset.theme==="dark"?"light":"dark";try{localStorage.setItem("rdx-theme",root.dataset.theme)}catch{}themeLabel();window.dispatchEvent(new Event("rdx-theme"))});
const sections=[...document.querySelectorAll(".paper-main section[id]")],toc=$("#toc");
if(toc)sections.forEach(s=>{const a=document.createElement("a");a.href="#"+s.id;a.textContent=s.querySelector("h2")?.textContent||s.id;toc.append(a)});
let current=0;function updateCurrent(){let idx=sections.findLastIndex(s=>s.getBoundingClientRect().top<150);current=Math.max(0,idx);toc?.querySelectorAll("a").forEach((a,i)=>a.classList.toggle("current",i===current));const pos=$("#slide-pos");if(pos)pos.textContent=(current+1)+" / "+sections.length}
window.addEventListener("scroll",updateCurrent,{passive:true});updateCurrent();
const p=$("#present");p?.addEventListener("click",()=>{const on=document.body.classList.toggle("present");p.setAttribute("aria-pressed",String(on));p.textContent=on?"通常表示":"発表モード";updateCurrent()});
function jump(d){const i=Math.min(sections.length-1,Math.max(0,current+d));sections[i]?.scrollIntoView({block:"start"});current=i;updateCurrent()}
$("#prev")?.addEventListener("click",()=>jump(-1));$("#next")?.addEventListener("click",()=>jump(1));document.addEventListener("keydown",e=>{if(!document.body.classList.contains("present")||/INPUT|SELECT|BUTTON|TEXTAREA/.test(e.target.tagName))return;if(e.key==="ArrowRight"){e.preventDefault();jump(1)}if(e.key==="ArrowLeft"){e.preventDefault();jump(-1)}if(e.key==="Escape")p?.click()});
$("#print")?.addEventListener("click",()=>window.print());
document.querySelectorAll(".qa").forEach(block=>block.querySelectorAll("button[data-answer]").forEach(b=>b.addEventListener("click",()=>{block.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));block.querySelector(".quiz-answer").hidden=false;block.querySelector(".quiz-answer").textContent=b.dataset.answer})));
const escape=s=>String(s).replace(/[&<>"']/g,x=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[x]));
const num=x=>Number(x).toLocaleString("ja-JP",{maximumFractionDigits:3});
window.RDX={escape,num,bar:(name,value,label,scale=1)=>'<div class="bar"><span>'+escape(name)+'</span><div class="bar-track"><div class="bar-fill" style="width:'+Math.max(0,Math.min(100,100*value/scale))+'%"></div></div><b>'+escape(label)+'</b></div>',metric:(value,caption)=>'<div class="metric"><strong>'+escape(value)+'</strong><small>'+escape(caption)+'</small></div>'};
})();
