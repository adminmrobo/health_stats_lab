(function(){
  /* 읽은 단계에 표시 — 저장하지 않는다 */
  var ids=['lv1','lv2a','lv2b','lv3a','lv3b','lv4a','lv4b','lv4c','lv5a','lv5b'];
  var nav=document.querySelector('#toc nav.top');
  if(nav)ids.forEach(function(id){
    var a=nav.querySelector('a[href="#'+id+'"]'),h=document.querySelector('#'+id+' h2');if(!a||!h)return;
    a.classList.add('s'+id.charAt(2));
    var sp=document.createElement('span');while(a.firstChild)sp.appendChild(a.firstChild);
    var s=document.createElement('small');s.textContent=h.textContent.replace(/^([①-⑤]|\S*\s?\d)(-\d)?\s*[·:：・]\s*/,'');
    a.appendChild(sp);a.appendChild(s);
  });
  if(!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(!e.isIntersecting)return;var a=document.querySelector('#toc a[href="#'+e.target.id.replace('end-','')+'"]');
    if(a)a.classList.add('read');io.unobserve(e.target);});});
  ids.forEach(function(id){var q=document.querySelector('#'+id+' .vz-step');if(q){q.id='end-'+id;io.observe(q);}});
})();
