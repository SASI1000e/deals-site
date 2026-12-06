(function(){   // Old Town 360: walk to the next stop instead of jumping (stops on the panorama, a short "step forward")
  if(typeof openStation!=='function'||typeof stations==='undefined'||typeof lang==='undefined') return;
  var $=function(i){return document.getElementById(i)}, scene=$('tour-scene'), fr=$('pano'), route=$('route');
  if(!scene||!fr) return;
  if(route) scene.appendChild(route);
  var T=__WALK_TXT__, reduce=matchMedia('(prefers-reduced-motion: reduce)').matches, orig=openStation, busy=false;
  var CAR='<svg width="58" height="30" viewBox="0 0 58 30" aria-hidden="true"><path d="M4 21c0-4 2-6 6-6.6l6-6.2C18 6.7 20 6 22.5 6h12c2.4 0 4.3.9 5.8 2.6l5 5.6 4.4.6c3.3.5 5.3 2.6 5.3 5.6V23H4z" fill="#10304a"/><circle cx="15" cy="23.5" r="5" fill="#f3c784" stroke="#10304a" stroke-width="2"/><circle cx="44" cy="23.5" r="5" fill="#f3c784" stroke="#10304a" stroke-width="2"/></svg>';
  var pill=document.createElement('div'); pill.className='rt-walk'; pill.hidden=true; pill.setAttribute('aria-live','polite');
  pill.innerHTML='<div class="row"><span class="ic" aria-hidden="true">🚶</span><div><b></b><small></small></div></div><div class="track" aria-hidden="true"><span></span></div>';
  scene.appendChild(pill);
  function ll(e){var m=/!1d(-?[\d.]+)!2d(-?[\d.]+)/.exec(e||''); return m?[+m[1],+m[2]]:null;}
  function dist(a,b){var r=Math.PI/180,dl=(b[0]-a[0])*r,dn=(b[1]-a[1])*r,h=Math.pow(Math.sin(dl/2),2)+Math.cos(a[0]*r)*Math.cos(b[0]*r)*Math.pow(Math.sin(dn/2),2); return 12742000*Math.asin(Math.sqrt(h));}
  window.openStation=function(index){
    var from=step, args=arguments, intro=$('intro');
    if(busy||!stations[index]||index===from||reduce||stations[index].harbor||stations[from].harbor||!fr.getAttribute('src')||(intro&&!intro.hidden)) return orig.apply(null,args);
    busy=true;
    var a=ll(stations[from].embed), b=ll(stations[index].embed), m=a&&b?dist(a,b):0, drive=m>1500, L=T[lang]||T.en, ic=pill.querySelector('.ic'), bar=pill.querySelector('.track span');
    var name=(content[lang]&&content[lang].titles[index])||'', rtl=document.documentElement.dir==='rtl';
    if(drive) ic.innerHTML=CAR; else ic.textContent='🚶';
    ic.style.transform=(drive?rtl:!rtl)?'scaleX(-1)':'';
    pill.querySelector('b').textContent=(drive?L[1]:L[0]).replace('{name}',name);
    pill.querySelector('small').textContent=drive||m<25?'':'⁦'+Math.round(m/10)*10+' m⁩';
    scene.classList.add('rt-walking'); bar.style.width='0'; pill.hidden=false;
    requestAnimationFrame(function(){pill.classList.add('on'); fr.classList.add('rt-leave');});
    var t0=performance.now(), span=drive?3400:2600;
    (function tick(now){var p=Math.min(1,(now-t0)/span); bar.style.width=(p*100)+'%'; if(p<1) requestAnimationFrame(tick);})(t0);
    setTimeout(function(){
      fr.classList.add('rt-load'); fr.classList.remove('rt-leave'); fr.classList.add('rt-come');
      var fired=false; function arrived(){ if(fired) return; fired=true; setTimeout(function(){
        fr.classList.remove('rt-load'); requestAnimationFrame(function(){requestAnimationFrame(function(){fr.classList.remove('rt-come');});});
        setTimeout(function(){ pill.classList.remove('on'); scene.classList.remove('rt-walking'); setTimeout(function(){pill.hidden=true; busy=false;},400); }, Math.max(700, span-(performance.now()-t0)));
      },450); }
      fr.addEventListener('load',arrived,{once:true}); setTimeout(arrived,4500);
      orig.apply(null,args);
    },1100);
  };
})();
