/* MY WAY cookie notice – "closed" is kept in localStorage for 6 months; no cookies */
(function(){
  var K='mw-consent', MAX=182*864e5, root=document.documentElement;
  function get(){ try{ var o=JSON.parse(localStorage.getItem(K)); if(o && Date.now()-o.t<MAX) return o.v; }catch(e){} return null; }
  window.mwConsent=get;
  var cb=document.getElementById('cb'); if(!cb) return;
  var opener=null;
  function setH(){ root.style.setProperty('--cbh', cb.hidden?'0px':cb.offsetHeight+'px'); }
  function show(focus){ cb.hidden=false; root.classList.add('cb-open'); setH(); if(focus){ var b=cb.querySelector('button'); b&&b.focus(); } }
  function hide(){ cb.hidden=true; root.classList.remove('cb-open'); setH(); }
  cb.addEventListener('click',function(ev){
    var b=ev.target.closest('button[data-c]'); if(!b) return;
    var v=b.getAttribute('data-c');
    try{ localStorage.setItem(K, JSON.stringify({v:v,t:Date.now()})); }catch(e){}
    hide();
    try{ document.dispatchEvent(new CustomEvent('mw-consent',{detail:v})); }catch(e){}
    if(opener){ opener.focus(); opener=null; }
  });
  window.addEventListener('resize',setH);
  if(!get()) show(false);
})();
