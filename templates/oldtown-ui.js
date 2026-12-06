(function(){
  var $=function(i){return document.getElementById(i)}, tour=$('tour'), main=tour&&tour.querySelector('main'), foot=tour&&tour.querySelector('footer');
  if(!main||!foot||$('rt-player')||!$('listen'))return;
  var p=document.createElement('div'); p.id='rt-player';
  p.innerHTML='<span class="captain-photo rt-av" aria-hidden="true"></span><div class="rt-play"></div><div class="rt-info"><div class="rt-line"></div><div class="rt-line2"></div></div><div class="rt-nav"></div>';
  p.querySelector('.rt-play').appendChild($('listen'));
  var l1=p.querySelector('.rt-line'), l2=p.querySelector('.rt-line2');
  l1.append($('counter'),$('title'),$('status')); l2.append($('transport'),$('guided'));
  p.querySelector('.rt-nav').append($('prev'),$('next'));
  p.prepend($('route-progress'));
  tour.insertBefore(p, foot);
  var ll=$('lindos-tour-link'), sm=ll&&ll.parentNode;
  if(ll){ ll.className='rt-next-tour'; ll.textContent='Lindos 360° →'; foot.appendChild(ll);
    if(sm) sm.innerHTML=sm.innerHTML.replace(/\s*·\s*$/,''); }
  var route=$('route');
  function center(){ var b=route.querySelector('[aria-current=true]'); if(!b)return;   // works in both directions, wherever the strip sits
    var r=route.getBoundingClientRect(), c=b.getBoundingClientRect();
    route.scrollBy({left:(c.left+c.width/2)-(r.left+r.width/2),behavior:'smooth'}); }
  new MutationObserver(center).observe(route,{subtree:true,attributes:true,attributeFilter:['aria-current']});
  setTimeout(center,400);
})();
