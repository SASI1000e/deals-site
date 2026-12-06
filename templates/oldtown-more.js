(function(){
  var D=__MORE__, $=function(i){return document.getElementById(i)};
  var tour=$('tour'), map=$('mapToggle'), sel=$('language');
  if(!tour||!map||$('rt-more-btn'))return;
  var GRID='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.6"/></svg>';
  var RING='<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2"><ellipse cx="17" cy="17" rx="15" ry="6.5"/><path d="M17 4v8M14 9l3 3 3-3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="17" r="2.2" fill="#fff" stroke="none"/></svg>';
  function L(){ var v=sel&&sel.value; return (v&&D.ui[v])?v:'en'; }
  // header button, next to the map
  var btn=document.createElement('button'); btn.type='button'; btn.id='rt-more-btn'; btn.className=map.className;
  btn.setAttribute('aria-haspopup','dialog'); btn.innerHTML=GRID+'<span class="rt-more-label"></span>';
  map.parentNode.insertBefore(btn,map);
  // the footer button replaces the single Lindos link
  var ll=$('lindos-tour-link'), fb=null;
  if(ll){ fb=document.createElement('button'); fb.type='button'; fb.className='rt-next-tour rt-more-foot'; fb.setAttribute('aria-haspopup','dialog');
    ll.parentNode.insertBefore(fb,ll); ll.hidden=true; ll.style.display='none'; }
  // the panel
  var back=document.createElement('div'); back.className='rt-more-back'; back.hidden=true;
  back.innerHTML='<div class="rt-more" role="dialog" aria-modal="true" aria-labelledby="rt-more-h"><div class="rt-more-head"><h2 id="rt-more-h"></h2><button type="button" class="rt-more-x" aria-label="×">×</button></div><ul></ul></div>';
  document.body.appendChild(back);
  var ul=back.querySelector('ul'), h=back.querySelector('h2'), x=back.querySelector('.rt-more-x'), last=null;
  function render(){
    var l=L(), u=D.ui[l]; h.textContent=u[0]; btn.querySelector('.rt-more-label').textContent=u[0];
    btn.setAttribute('aria-label',u[0]); btn.title=u[0]; if(fb) fb.textContent=u[0]+(l==='he'?' ←':' →');
    back.dir=(l==='he')?'rtl':'ltr'; back.lang=l; ul.innerHTML='';
    D.tours.forEach(function(t){
      var li=document.createElement('li'), a=document.createElement('a'), b=document.createElement('b'), s=document.createElement('small');
      a.href=(l==='en'?'':'/'+l)+'/guides/'+t.slug+'/'; a.style.setProperty('--c1',t.c[0]); a.style.setProperty('--c2',t.c[1]);
      a.innerHTML=RING; b.textContent=t.title[l]||t.title.en; s.textContent=u[1].replace('{n}',t.n);
      a.append(b,s); li.append(a); ul.append(li);
    });
  }
  function open(e){ last=e&&e.currentTarget; render(); back.hidden=false; requestAnimationFrame(function(){back.classList.add('open')});
    var a=ul.querySelector('a'); if(a) a.focus(); }
  function close(){ back.classList.remove('open'); setTimeout(function(){back.hidden=true},200); if(last) last.focus(); }
  btn.addEventListener('click',open); if(fb) fb.addEventListener('click',open);
  x.addEventListener('click',close);
  back.addEventListener('click',function(e){ if(e.target===back) close(); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!back.hidden) close(); });
  if(sel) sel.addEventListener('change',render);
  render(); setTimeout(render,0);
})();
