(function(){
  var t=document.querySelector('.nav-toggle'),n=document.getElementById('nav');
  if(t&&n)t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o?'true':'false');});
  var q=document.querySelector('[data-filter]');
  if(q){var tb=document.getElementById(q.dataset.filter),rows=tb.tBodies[0].rows,none=document.querySelector('.no-results');
    q.addEventListener('input',function(){var v=q.value.trim().toLowerCase().replace(/^#/,''),shown=0;
      for(var i=0;i<rows.length;i++){var s=rows[i].textContent.toLowerCase();
        var m=!v||s.indexOf(v)>-1||(/^\d+$/.test(v)&&parseInt(rows[i].cells[0].textContent,10)===parseInt(v,10));
        rows[i].hidden=!m;if(m)shown++;}
      if(none)none.hidden=shown>0;});}
})();
(function(){var r=document.querySelectorAll('form input[name=redirect]');for(var i=0;i<r.length;i++)r[i].value=new URL('thank-you.html',location.href).href;})();
(function(){
  var links=[].slice.call(document.querySelectorAll('a.lb'));if(!links.length)return;
  var i=0,box=document.createElement('div');box.className='lightbox';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-label','Photo viewer');box.hidden=true;
  box.innerHTML='<button class="lb-close" aria-label="Close">&times;</button><button class="lb-prev" aria-label="Previous photo">&#8249;</button><figure><img alt=""><figcaption></figcaption></figure><button class="lb-next" aria-label="Next photo">&#8250;</button>';
  document.body.appendChild(box);
  var img=box.querySelector('img'),cap=box.querySelector('figcaption'),last=null;
  function show(n){i=(n+links.length)%links.length;var a=links[i],alt=a.querySelector('img').alt;img.src=a.href;img.alt=alt;cap.textContent=(i+1)+' / '+links.length+'  ·  '+alt;}
  function open(n){last=document.activeElement;show(n);box.hidden=false;document.documentElement.style.overflow='hidden';box.querySelector('.lb-close').focus();}
  function close(){box.hidden=true;document.documentElement.style.overflow='';if(last)last.focus();}
  links.forEach(function(a,n){a.addEventListener('click',function(e){e.preventDefault();open(n);});});
  box.querySelector('.lb-close').addEventListener('click',close);
  box.querySelector('.lb-prev').addEventListener('click',function(){show(i-1);});
  box.querySelector('.lb-next').addEventListener('click',function(){show(i+1);});
  box.addEventListener('click',function(e){if(e.target===box||e.target.tagName==='FIGURE')close();});
  document.addEventListener('keydown',function(e){if(box.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')show(i-1);else if(e.key==='ArrowRight')show(i+1);});
  var x0=null;box.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
  box.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)show(dx<0?i+1:i-1);x0=null;});
})();
