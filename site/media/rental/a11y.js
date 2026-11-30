/* MY WAY accessibility menu – settings kept in sessionStorage only (deleted when the tab closes) */
(function(){
  var KEY='mw-a11y', root=document.documentElement, wrap=document.getElementById('a11y');
  if(!wrap) return;
  var btn=wrap.querySelector('.a11y-btn'), panel=document.getElementById('a11y-panel'), pct=document.getElementById('a11y-pct');
  var TOGS=['contrast','gray','links','font','spacing','motion'], SIZES=[100,112.5,125,137.5,150];
  var st={fs:0};
  try{ st=JSON.parse(sessionStorage.getItem(KEY))||st; }catch(e){}
  function save(){ try{ var any=st.fs||TOGS.some(function(k){return st[k]}); if(any) sessionStorage.setItem(KEY,JSON.stringify(st)); else sessionStorage.removeItem(KEY); }catch(e){} }
  function stopMotion(on){
    document.querySelectorAll('video').forEach(function(v){
      if(on){ v.removeAttribute('autoplay'); v.dataset.user='paused'; if(!v.paused) v.pause(); }
    });
  }
  function apply(){
    for(var i=1;i<SIZES.length;i++) root.classList.toggle('a11y-fs'+i, st.fs===i);
    TOGS.forEach(function(k){
      root.classList.toggle('a11y-'+k, !!st[k]);
      var b=wrap.querySelector('[data-t="'+k+'"]'); if(b) b.setAttribute('aria-pressed', st[k]?'true':'false');
    });
    pct.textContent=Math.round(SIZES[st.fs||0])+'%';
    stopMotion(!!st.motion);
  }
  function open(o){
    panel.hidden=!o; btn.setAttribute('aria-expanded', o?'true':'false');
    if(o){ var f=panel.querySelector('button'); f&&f.focus(); }
  }
  btn.addEventListener('click',function(){ open(panel.hidden); });
  wrap.querySelector('.a11y-x').addEventListener('click',function(){ open(false); btn.focus(); });
  panel.addEventListener('click',function(ev){
    var b=ev.target.closest('button'); if(!b) return;
    var t=b.getAttribute('data-t'), a=b.getAttribute('data-a');
    if(t){ st[t]=!st[t]; }
    else if(a==='inc'){ st.fs=Math.min(SIZES.length-1,(st.fs||0)+1); }
    else if(a==='dec'){ st.fs=Math.max(0,(st.fs||0)-1); }
    else if(a==='reset'){ st={fs:0}; }
    else return;
    apply(); save();
  });
  document.addEventListener('keydown',function(ev){ if(ev.key==='Escape' && !panel.hidden){ open(false); btn.focus(); } });
  document.addEventListener('click',function(ev){ if(!panel.hidden && !wrap.contains(ev.target)) open(false); });
  apply();
})();
