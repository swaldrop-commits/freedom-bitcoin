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
