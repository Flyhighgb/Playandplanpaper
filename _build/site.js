(function(){
  var doc=document, $=function(s,r){return (r||doc).querySelector(s);}, $$=function(s,r){return Array.prototype.slice.call((r||doc).querySelectorAll(s));};
  var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem('ppp:'+k));localStorage.setItem('ppp:'+k,JSON.stringify(v));}catch(e){return null;}}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}

  /* Christmas countdown */
  var d=$('#days');
  if(d){var n=new Date(),y=(n.getMonth()===11&&n.getDate()>25)?n.getFullYear()+1:n.getFullYear();
    d.textContent=Math.ceil((new Date(y,11,25)-new Date(n.getFullYear(),n.getMonth(),n.getDate()))/864e5);}

  /* Hub filter chips */
  $$('.chips button').forEach(function(b){b.addEventListener('click',function(){
    $$('.chips button').forEach(function(o){o.setAttribute('aria-pressed',o===b);});
    var f=b.dataset.f;$$('#hub-grid .card').forEach(function(c){c.hidden=!(f==='all'||c.dataset.f.split(' ').indexOf(f)>-1);});
  });});

  /* Product gallery */
  $$('.thumbs button').forEach(function(b){b.addEventListener('click',function(){
    $$('.thumbs button').forEach(function(o){o.setAttribute('aria-pressed',o===b);});
    $('#pdp-main').src=b.dataset.src;
  });});

  /* Paper confetti */
  function confetti(x,y){
    if(calm)return;
    var cols=['#B8434E','#E8A93B','#2F5D50','#A9C3B3','#FAF5EB'],box=doc.createElement('div');box.className='confetti';box.setAttribute('aria-hidden','true');
    for(var i=0;i<42;i++){var p=doc.createElement('i');p.style.left=x+'px';p.style.top=y+'px';p.style.background=cols[i%5];
      p.style.setProperty('--dx',(Math.random()*360-180)+'px');p.style.setProperty('--dy',(Math.random()*-260-80)+'px');
      p.style.setProperty('--rot',(Math.random()*720-360)+'deg');p.style.animationDelay=(Math.random()*.12)+'s';box.appendChild(p);}
    doc.body.appendChild(box);setTimeout(function(){box.remove();},2200);
  }

  /* Tap-to-reveal answers and punchlines */
  function flip(el,on){el.classList.toggle('on',on);el.setAttribute('aria-pressed',el.classList.contains('on'));}
  $$('.rv').forEach(function(el){
    el.setAttribute('role','button');el.setAttribute('tabindex','0');el.setAttribute('aria-pressed','false');el.title='Tap to reveal';
    el.addEventListener('click',function(){flip(el);});
    el.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();flip(el);}});
  });
  $$('.rv-all').forEach(function(b){b.addEventListener('click',function(){
    var list=b.nextElementSibling,all=$$('.rv',list),open=b.getAttribute('aria-pressed')!=='true';
    all.forEach(function(el){flip(el,open);});b.setAttribute('aria-pressed',open);b.textContent=open?'Hide the answers':'Show all the answers';
  });});

  /* Tickable hunt lists, remembered on this device */
  $$('.tick').forEach(function(list){
    var key='tick:'+list.dataset.key,saved=store(key)||[],boxes=$$('input',list),prog=list.previousElementSibling;
    function upd(celebrate){
      var on=[];boxes.forEach(function(b,i){if(b.checked)on.push(i);b.closest('li').classList.toggle('done',b.checked);});
      store(key,on);
      if(prog&&prog.classList.contains('tick-prog')){
        prog.querySelector('b').textContent=on.length+' of '+boxes.length;
        prog.querySelector('.bar i').style.width=(100*on.length/boxes.length)+'%';
        var all=on.length===boxes.length;prog.classList.toggle('all',all);
        if(all&&celebrate){var r=prog.getBoundingClientRect();confetti(r.left+r.width/2,r.top);}
      }
    }
    boxes.forEach(function(b,i){b.checked=saved.indexOf(i)>-1;b.addEventListener('change',function(){upd(true);});});
    var reset=prog&&prog.querySelector('button');
    if(reset)reset.addEventListener('click',function(){boxes.forEach(function(b){b.checked=false;});upd(false);});
    upd(false);
  });

  /* Game finder (home page) */
  var fd=$('#finder-data');
  if(fd){
    var data=JSON.parse(fd.textContent),form=$('#finder'),out=$('#finder-out'),picks={};
    var audName={kids:'kids',family:'all ages',adults:'grown-ups',work:'work and school groups'};
    function size(m,x){return m===x?(m===2?'2 players':m+' players'):(x>=50?m+' to 50+ players':m+' to '+x+' players');}
    function run(){
      var done=['occ','aud','size'].filter(function(k){return picks[k];}).length;
      $('#finder-step').textContent=done<3?'Question '+(done+1)+' of 3':'Here are your best matches';
      if(done<3)return;
      var sz=picks.size.split('-').map(Number);
      var scored=data.map(function(p,i){
        var s=0;if(p.occ.indexOf(picks.occ)>-1)s+=10;else if(p.occ.indexOf('any')>-1)s+=2;
        if(p.aud.indexOf(picks.aud)>-1)s+=4;
        if(p.min<=sz[1]&&p.max>=sz[0])s+=3;
        return {p:p,s:s-i*.01};
      }).filter(function(o){return o.s>=6;}).sort(function(a,b){return b.s-a.s;}).slice(0,3);
      if(!scored.length){out.innerHTML='<p class="finder-none">Nothing fits that mix just yet. Try a different group size, or <a href="/party-games/">browse all party games</a>.</p>';return;}
      out.innerHTML=scored.map(function(o,i){var p=o.p;
        return '<a class="pick'+(i===0?' best':'')+'" href="/p/'+p.s+'/" style="--i:'+i+'">'+(i===0?'<span class="stamp">Best<br>match</span>':'')+
          '<img src="/img/t/'+p.s+'-1.webp" alt="" width="240" height="240" loading="lazy"><span class="pk"><b>'+esc(p.n)+'</b><small>'+esc(p.short)+'</small>'+
          '<em>For '+audName[p.aud[0]]+' · '+size(p.min,p.max)+'</em></span></a>';}).join('');
      if(!calm&&window.innerWidth<800)out.scrollIntoView({behavior:'smooth',block:'nearest'});
    }
    form.addEventListener('change',function(e){picks[e.target.name]=e.target.value;run();});
    form.addEventListener('submit',function(e){e.preventDefault();});
    run();
  }

  /* Treasure hunt trail builder */
  var td=$('#trail-data');
  if(td){
    var T=JSON.parse(td.textContent),tf=$('#trail'),tout=$('#trail-out'),cnt=$('#trail-n'),cntv=$('#trail-nv'),seed=0;
    function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
    function build(reshuffle){
      var type=tf.elements.type.value,set=T[type],n=Math.min(+cnt.value,type==='kids'?12:set.length),rooms=$$('input[name=room]:checked',tf).map(function(r){return r.value;});
      $('#trail-rooms').hidden=type!=='kids';
      if(type==='kids'){set=set.filter(function(c){return rooms.indexOf(c[2])>-1;});}
      var pool=type==='bday'?set:(reshuffle||!build.last||build.last.type!==type?shuffle(set):build.last.pool);
      var pick=type==='bday'?pool.slice(0,Math.max(1,n-1)).concat([pool[pool.length-1]]).slice(-n):pool.slice(0,n);
      build.last={type:type,pool:pool};
      cntv.textContent=n;
      if(pick.length<2){tout.innerHTML='<p class="finder-none">Pick a few more rooms to make a trail.</p>';return;}
      var prize=tf.elements.prize.value.trim()||'The treasure';
      var html=pick.map(function(c,i){
        var where=i===0?'Hand this one to the hunters':'Hide it: '+pick[i-1][0];
        return '<li style="--i:'+i+'"><span class="no">Clue '+(i+1)+'</span><p>“'+esc(c[1])+'”</p><span class="where">'+esc(where)+'</span></li>';
      }).join('');
      html+='<li class="prize" style="--i:'+pick.length+'"><span class="no">The finish</span><p>'+esc(prize)+'</p><span class="where">Hide it: '+esc(pick[pick.length-1][0])+'</span></li>';
      tout.innerHTML='<ol class="trail-list">'+html+'</ol>';
      $('#trail-sum').textContent=pick.length+' clues · about '+Math.round(pick.length*2+3)+' minutes';
    }
    tf.addEventListener('input',function(e){if(e.target.name!=='prize')build(e.target.name==='type');else build(false);});
    $('#trail-shuffle').addEventListener('click',function(){build(true);});
    $('#trail-print').addEventListener('click',function(){doc.documentElement.classList.add('print-trail');window.print();});
    window.addEventListener('afterprint',function(){doc.documentElement.classList.remove('print-trail');});
    build(true);
  }

  /* Scroll-in: cards land like paper on a desk */
  if(!calm&&'IntersectionObserver' in window){
    var els=$$('.grid .card, .posts .post, .occ a, .steps > *, .pick, .inline-prod');
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el){var sib=Array.prototype.indexOf.call(el.parentNode.children,el)%4;el.style.setProperty('--d',(sib*70)+'ms');el.classList.add('land');io.observe(el);});
  }

  /* Hero: prints drift a little with the pointer */
  var fan=$('.fan');
  if(fan&&!calm&&matchMedia('(pointer:fine)').matches){
    var figs=$$('figure',fan);figs.forEach(function(f){f.addEventListener('animationend',function(){f.style.animation='none';});});
    fan.parentNode.addEventListener('pointermove',function(e){var r=fan.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
      figs.forEach(function(f,i){var k=(i+1)*5;f.style.translate=(x*k)+'px '+(y*k)+'px';});});
    fan.parentNode.addEventListener('pointerleave',function(){figs.forEach(function(f){f.style.translate='';});});
  }
})();
