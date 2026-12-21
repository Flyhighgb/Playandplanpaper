/* Play & Plan Paper — printable makers. No libraries, no tracking. */
(function(){
"use strict";
var doc=document,$=function(s,r){return (r||doc).querySelector(s);},$$=function(s,r){return Array.prototype.slice.call((r||doc).querySelectorAll(s));};
doc.documentElement.classList.add("js");
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem("ppp:"+k));localStorage.setItem("ppp:"+k,JSON.stringify(v));}catch(e){return null;}}
function lines(t){return String(t||"").split(/\n|,(?![^(]*\))/).map(function(s){return s.trim();}).filter(Boolean);}
function wrap(inner,land){return '<div class="sheet-wrap"><div class="sheet'+(land?" land":"")+'">'+inner+'</div></div>';}
var FOOT='<div class="s-foot"><span>playandplanpaper.com</span><span>Free printable</span></div>';

/* ---------- fit A4 sheets to the stage ---------- */
function fit(){
  $$("[data-fit]").forEach(function(st){
    var sh=$(".sheets",st),first=sh&&$(".sheet-wrap",sh);if(!first)return;
    sh.style.setProperty("--z",1);
    var cs=getComputedStyle(st),avail=st.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight);
    var max=parseFloat(st.dataset.fit)||1;
    sh.style.setProperty("--z",Math.min(max,avail/first.offsetWidth).toFixed(3));
  });
}
window.addEventListener("resize",fit);

/* ---------- dates and UK holidays ---------- */
var MONTHS=["January","February","March","April","May","June","July","August","September","October","November","December"];
var DOW=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"];
function easter(y){var a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*m+114)/31),da=((h+l-7*m+114)%31)+1;return new Date(y,mo-1,da);}
function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x;}
function key(d){return d.getFullYear()+"-"+(d.getMonth()+1)+"-"+d.getDate();}
function nth(y,m,dow,n){/* dow: 0=Sun..6=Sat; n=-1 last */
  if(n>0){var d=new Date(y,m,1);while(d.getDay()!==dow)d=add(d,1);return add(d,7*(n-1));}
  var e=new Date(y,m+1,0);while(e.getDay()!==dow)e=add(e,-1);return e;}
function holidays(y,region){
  var out={},fixed=[[new Date(y,0,1),"New Year's Day"]];
  if(region==="sco")fixed.push([new Date(y,0,2),"2nd January"]);
  if(region==="ni"){fixed.push([new Date(y,2,17),"St Patrick's Day"]);fixed.push([new Date(y,6,12),"Battle of the Boyne"]);}
  if(region==="sco")fixed.push([new Date(y,10,30),"St Andrew's Day"]);
  fixed.push([new Date(y,11,25),"Christmas Day"],[new Date(y,11,26),"Boxing Day"]);
  var e=easter(y);
  out[key(add(e,-2))]="Good Friday";
  if(region!=="sco")out[key(add(e,1))]="Easter Monday";
  out[key(nth(y,4,1,1))]="Early May bank holiday";
  out[key(nth(y,4,1,-1))]="Spring bank holiday";
  out[key(region==="sco"?nth(y,7,1,1):nth(y,7,1,-1))]="Summer bank holiday";
  fixed.forEach(function(f){var w=f[0].getDay();if(w!==0&&w!==6)out[key(f[0])]=f[1];});
  fixed.forEach(function(f){var w=f[0].getDay();if(w===0||w===6){var d=f[0];while(d.getDay()===0||d.getDay()===6||out[key(d)])d=add(d,1);out[key(d)]=f[1]+" (substitute day)";}});
  return out;
}
function special(y,region){
  var e=easter(y),s={};
  function put(d,t){var k=key(d);s[k]=(s[k]?s[k]+" · ":"")+t;}
  put(new Date(y,0,25),"Burns Night");put(new Date(y,1,14),"Valentine's Day");put(add(e,-47),"Pancake Day");
  put(new Date(y,2,1),"St David's Day");put(add(e,-21),"Mother's Day");if(region!=="ni")put(new Date(y,2,17),"St Patrick's Day");
  put(nth(y,2,0,-1),"Clocks go forward");put(new Date(y,3,1),"April Fools' Day");put(e,"Easter Sunday");put(new Date(y,3,23),"St George's Day");
  put(nth(y,5,0,3),"Father's Day");put(new Date(y,9,31),"Halloween");put(nth(y,9,0,-1),"Clocks go back");put(new Date(y,10,5),"Bonfire Night");
  put(nth(y,10,0,2),"Remembrance Sunday");if(region!=="sco")put(new Date(y,10,30),"St Andrew's Day");put(new Date(y,11,24),"Christmas Eve");put(new Date(y,11,31),"New Year's Eve");
  return s;
}
function parseEvents(t,y){
  var ev={};String(t||"").split("\n").forEach(function(l){
    var m=l.trim().match(/^(\d{1,2})[\/.\-](\d{1,2})(?:[\/.\-](\d{2,4}))?\s+(.+)$/);if(!m)return;
    var yy=m[3]?(m[3].length===2?2000+ +m[3]:+m[3]):null;if(yy&&yy!==y)return;
    var k=y+"-"+(+m[2])+"-"+(+m[1]);ev[k]=(ev[k]?ev[k]+" · ":"")+m[4];});
  return ev;
}
function monthGrid(y,m,o){
  var mon=o.start!=="sun",first=new Date(y,m,1),lead=mon?(first.getDay()+6)%7:first.getDay(),days=new Date(y,m+1,0).getDate();
  var weeks=Math.ceil((lead+days)/7),names=mon?DOW:["Sunday"].concat(DOW.slice(0,6));
  var h='<div class="cal" style="grid-template-rows:auto repeat('+weeks+',1fr)">';
  names.forEach(function(n){h+='<div class="dow">'+(o.short?n.slice(0,3):n)+"</div>";});
  for(var i=0;i<weeks*7;i++){
    var d=new Date(y,m,1-lead+i),k=key(d),inm=d.getMonth()===m,wk=d.getDay()===0||d.getDay()===6;
    h+='<div class="d'+(inm?"":" out")+(wk?" wk":"")+'"><b>'+d.getDate()+"</b>";
    if(inm){if(o.hol[k])h+='<i class="bh">'+esc(o.hol[k])+"</i>";if(o.spec&&o.spec[k])h+="<i>"+esc(o.spec[k])+"</i>";if(o.ev[k])h+='<i class="ev">'+esc(o.ev[k])+"</i>";}
    h+="</div>";}
  return h+"</div>";
}
function calSheet(y,m,o){
  var land=o.orient!=="port";
  return wrap('<div class="cal-head"><span class="m">'+MONTHS[m]+'</span><span class="y">'+(o.title?esc(o.title)+" · ":"")+y+"</span></div>"+monthGrid(y,m,o)+FOOT,land);
}
function yearSheet(y,o){
  var land=o.orient!=="port",mon=o.start!=="sun",h='<div class="cal-head"><span class="m">'+y+'</span><span class="y">'+esc(o.title||"Year planner")+'</span></div><div class="yr'+(land?"":" p")+'">';
  for(var m=0;m<12;m++){
    var first=new Date(y,m,1),lead=mon?(first.getDay()+6)%7:first.getDay(),days=new Date(y,m+1,0).getDate();
    h+='<div class="mini"><h4>'+MONTHS[m]+"</h4><table><tr>"+(mon?"MTWTFSS":"SMTWTFS").split("").map(function(c){return "<th>"+c+"</th>";}).join("")+"</tr><tr>";
    for(var i=0;i<lead;i++)h+="<td></td>";
    for(var d=1;d<=days;d++){var dt=new Date(y,m,d),c=[];if(o.hol[key(dt)])c.push("bh");if(dt.getDay()===0||dt.getDay()===6)c.push("wk");
      h+='<td class="'+c.join(" ")+'"'+(o.hol[key(dt)]?' title="'+esc(o.hol[key(dt)])+'"':"")+">"+d+"</td>";if((lead+d)%7===0&&d<days)h+="</tr><tr>";}
    h+="</tr></table></div>";}
  return wrap(h+'</div><div class="s-foot"><span>Highlighted: UK bank holidays ('+({ew:"England & Wales",sco:"Scotland",ni:"Northern Ireland"}[o.region]||"")+')</span><span>playandplanpaper.com</span></div>',land);
}

/* ---------- tool renderers ---------- */
var R={};
R.calendar=function(f){
  var y=+f.year||new Date().getFullYear(),which=f.month,o={start:f.start,orient:f.orient,title:f.title,region:f.region,short:f.orient==="port"};
  o.hol=f.region==="none"?{}:holidays(y,f.region);o.spec=f.special?special(y,f.region):null;o.ev=parseEvents(f.events,y);
  if(f.region==="none")o.region="ew";
  if(which==="year")return yearSheet(y,o);
  if(which==="all"){var s="";for(var m=0;m<12;m++)s+=calSheet(y,m,o);return s;}
  return calSheet(y,+which,o);
};
function bingoCard(words,n,free,title,pt,letters){
  var cells=shuffle(words).slice(0,n*n-(free?1:0)),mid=Math.floor(n*n/2),h="";
  if(free)cells.splice(mid,0,null);
  var g=(letters&&n===5?'<div class="bingo-letters" style="grid-template-columns:repeat(5,1fr)">'+"BINGO".split("").map(function(l){return "<span>"+l+"</span>";}).join("")+"</div>":"");
  h+=g+'<div class="bingo" style="grid-template-columns:repeat('+n+',1fr);grid-template-rows:repeat('+n+',1fr);font-size:'+pt+'pt">';
  cells.forEach(function(w){h+=w===null?'<div class="free">FREE</div>':"<div>"+esc(w)+"</div>";});
  return h+"</div>";
}
function tickets90(){
  for(var tries=0;tries<500;tries++){
    var cnt=[1,1,1,1,1,1,1,1,1],left=6;
    while(left){var c=Math.floor(Math.random()*9);if(cnt[c]<3){cnt[c]++;left--;}}
    var rows=[0,0,0],grid=[[],[],[]],ok=true;
    var order=shuffle([0,1,2,3,4,5,6,7,8]).sort(function(a,b){return cnt[b]-cnt[a];});
    for(var oi=0;oi<9&&ok;oi++){var c2=order[oi],avail=[0,1,2].filter(function(r){return rows[r]<5;});
      if(avail.length<cnt[c2]){ok=false;break;}
      avail=shuffle(avail).sort(function(a,b){return rows[a]-rows[b];}).slice(0,cnt[c2]);
      avail.forEach(function(r){rows[r]++;grid[r][c2]=true;});}
    if(!ok||rows.join()!=="5,5,5")continue;
    var t=[[],[],[]];
    for(var c3=0;c3<9;c3++){var lo=c3===0?1:c3*10,hi=c3===8?90:c3*10+9,pool=[];for(var v=lo;v<=hi;v++)pool.push(v);
      var nums=shuffle(pool).slice(0,cnt[c3]).sort(function(a,b){return a-b;}),ni=0;
      for(var r=0;r<3;r++)t[r][c3]=grid[r][c3]?nums[ni++]:"";}
    return t;}
}
R.bingo=function(f){
  var out="",title=f.title||"Bingo";
  if(f.mode==="90"){
    var count=Math.max(1,Math.min(60,+f.count||6)),pages=Math.ceil(count/6);
    for(var p=0;p<pages;p++){var h='<div class="bingo-head"><span class="s-title">'+esc(title)+'</span></div><div class="tix">';
      for(var i=p*6;i<Math.min(count,p*6+6);i++){var t=tickets90();h+='<div class="tix-row">'+t.map(function(r){return r.map(function(v){return "<div>"+v+"</div>";}).join("");}).join("")+"</div>";}
      out+=wrap(h+"</div>"+FOOT);}
    var b='<div class="s-title">Caller\'s board 1 to 90</div><div class="board">';for(var n=1;n<=90;n++)b+="<div>"+n+"</div>";
    return out+wrap(b+'</div><p class="s-sub" style="margin-top:6mm">Cut out the numbers or cross them off as you call them.</p>'+FOOT);
  }
  var words=lines(f.words),n=+f.size||5,free=!!f.free&&n%2===1,need=n*n-(free?1:0);
  if(words.length<need)return wrap('<div class="s-title">Add more words</div><p class="s-sub" style="margin-top:0">A '+n+'x'+n+' card needs at least '+need+' words. You have '+words.length+'. Add more in the word list, or choose a smaller grid.</p>');
  var cnt=Math.max(1,Math.min(60,+f.count||1)),per=f.per==="2"?2:1,pt={3:22,4:17,5:13}[n]*(per===2?.78:1);
  for(var i2=0;i2<cnt;i2+=per){
    if(per===1)out+=wrap('<div class="bingo-head"><span class="s-title">'+esc(title)+'</span></div>'+bingoCard(words,n,free,title,pt,f.letters)+'<p class="s-sub" style="margin:5mm 0 0">Name: ______________________</p>'+FOOT);
    else{var hh='<div class="two">';for(var j=i2;j<Math.min(cnt,i2+2);j++)hh+='<div><div class="s-title" style="font-size:20pt;margin-bottom:3mm">'+esc(title)+"</div>"+bingoCard(words,n,free,title,pt,f.letters)+"</div>";out+=wrap(hh+"</div>"+FOOT);}
  }
  if(f.calls){var per2=60;for(var s=0;s<words.length;s+=per2){var cc='<div class="s-title">Calling cards</div><p class="s-sub">Cut along the dotted lines, put them in a hat and draw one at a time.</p><div class="callers">';
    words.slice(s,s+per2).forEach(function(w){cc+="<div>"+esc(w)+"</div>";});out+=wrap(cc+"</div>"+FOOT);}}
  return out;
};
R.chart=function(f){
  var names=lines(f.names);if(!names.length)names=[""];var tasks=lines(f.tasks).slice(0,14),out="";
  names.slice(0,8).forEach(function(nm){
    var who=nm?esc(nm)+"'s ":"My ";
    if(f.mode==="reward"){var n=+f.stars||20,cols=n<=10?5:n<=20?5:6,h='<div class="s-title">'+who+'reward chart</div><p class="s-sub">'+esc(f.goaltext||"I'm working on: ______________________________")+'</p><div class="stars" style="grid-template-columns:repeat('+cols+',1fr)">';
      for(var i=1;i<=n;i++)h+="<div>"+i+"</div>";
      h+='</div><div class="goal"><div><span>When I get '+n+' stars I get</span>'+esc(f.reward||"")+'</div><div><span>Started on</span></div></div>';
      out+=wrap(h+FOOT);}
    else{var days=f.days==="5"?["Mon","Tue","Wed","Thu","Fri"]:["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
      var t='<div class="s-title">'+who+(esc(f.title)||"chore chart")+'</div><p class="s-sub">Week of ______________ &nbsp;&nbsp; Tick or add a sticker when it\'s done.</p><table class="chart"><thead><tr><th></th>'+days.map(function(d){return "<th>"+d+"</th>";}).join("")+"</tr></thead><tbody>";
      (tasks.length?tasks:["","",""]).forEach(function(k){t+="<tr><th>"+esc(k)+"</th>"+days.map(function(){return "<td><span></span></td>";}).join("")+"</tr>";});
      t+='</tbody></table><div class="goal"><div><span>Stars this week</span></div><div><span>My reward</span>'+esc(f.reward||"")+"</div></div>";
      out+=wrap(t+FOOT,true);}
  });
  return out;
};
R.hunt=function(f,data){
  var set=data.sets[f.set]||data.sets[Object.keys(data.sets)[0]],picked=$$('input[name="loc"]:checked').map(function(c){return +c.value;});
  var items=picked.map(function(i){return set.items[i];}).filter(Boolean);if(f.order==="shuffle")items=shuffle(items);
  if(!items.length)return wrap('<div class="s-title">Pick some hiding places</div><p class="s-sub" style="margin-top:0">Tick at least three places in the list to make a hunt.</p>');
  var who=f.name?esc(f.name):"you",prize=f.prize||"the treasure";
  var s='<div class="s-title">Treasure hunt setup</div><p class="s-sub">For grown-ups only. Hide each card where it says, then hand '+who+' card 1. Put '+esc(prize)+' at the last place.</p><table class="setup"><tr><th>Card</th><th>Hide it at</th><th>Its clue leads to</th><th class="tickc">Hidden</th></tr>';
  items.forEach(function(it,i){s+="<tr><td>"+(i+1)+"</td><td>"+(i===0?"<b>Give it by hand</b>":esc(items[i-1].place))+"</td><td>"+esc(it.place)+"</td><td>☐</td></tr>";});
  s+='<tr><td>★</td><td>'+esc(items[items.length-1].place)+"</td><td><b>"+esc(prize)+"</b></td><td>☐</td></tr></table>";
  var out=wrap(s+FOOT);
  for(var p=0;p<items.length;p+=6){var c='<div class="cards6">';
    for(var i=p;i<p+6;i++){var it=items[i];if(!it){c+="<div></div>";continue;}
      c+='<div class="'+(i===0?"start":"")+'"><span class="n"><b>'+(i+1)+"</b>"+(i===0?"Start here"+(f.name?", "+esc(f.name):""):"Clue "+(i+1)+" of "+items.length)+"</span><p>"+esc(it.clue)+"</p></div>";}
    out+=wrap(c+"</div>"+FOOT);}
  return out;
};
R.quiz=function(f){
  var rounds=Math.max(1,Math.min(12,+f.rounds||6)),q=Math.max(3,Math.min(25,+f.q||10)),names=lines(f.names),out="",title=f.title||"Quiz night";
  var head='<div class="s-title">'+esc(title)+'</div><div class="qhead"><div><span>Team name</span></div><div><span>Table</span></div></div>';
  var perPage=q<=10?2:1,r=0;
  while(r<rounds){var h=head;for(var k=0;k<perPage&&r<rounds;k++,r++){
      h+='<div class="round" style="flex:1"><h3>Round '+(r+1)+(names[r]?": "+esc(names[r]):"")+"<small>Score ____ / "+q+'</small></h3><div class="lines'+(q>12?" two-col":"")+'" style="'+(q>12?"grid-template-rows:repeat("+Math.ceil(q/2)+",9mm)":"")+'">';
      for(var i=1;i<=q;i++)h+="<div><span>"+i+"</span></div>";h+="</div></div>";}
    out+=wrap(h+FOOT);}
  if(f.score){var teams=Math.max(4,Math.min(16,+f.teams||8)),s='<div class="s-title">Scoreboard</div><p class="s-sub">'+esc(title)+'</p><table class="score"><thead><tr><th>Team</th>';
    for(var c=1;c<=rounds;c++)s+="<th>R"+c+"</th>";s+="<th>Total</th></tr></thead><tbody>";
    for(var t=0;t<teams;t++){s+="<tr><td></td>";for(var c2=0;c2<=rounds;c2++)s+="<td></td>";s+="</tr>";}
    out+=wrap(s+"</tbody></table>"+FOOT,rounds>6);}
  return out;
};

/* ---------- wire up tool forms ---------- */
$$("form[data-tool]").forEach(function(form){
  var name=form.dataset.tool,stage=$("#"+form.dataset.stage),sheets=$(".sheets",stage),count=$(".count",stage),data=null;
  var dj=$("#tool-data");if(dj)data=JSON.parse(dj.textContent);
  function read(){var o={};$$("input,select,textarea",form).forEach(function(el){if(!el.name||el.name==="loc")return;
      if(el.type==="checkbox")o[el.name]=el.checked;else if(el.type==="radio"){if(el.checked)o[el.name]=el.value;}else o[el.name]=el.value;});return o;}
  function draw(){sheets.innerHTML=R[name](read(),data);var n=$$(".sheet",sheets).length;if(count)count.textContent=n+(n===1?" page":" pages")+", A4";fit();}
  form.addEventListener("input",function(e){if(e.target.dataset.rebuild)rebuild();draw();});
  form.addEventListener("change",draw);
  form.addEventListener("submit",function(e){e.preventDefault();});
  $$("[data-shuffle]").forEach(function(b){b.addEventListener("click",draw);});
  $$("[data-print]").forEach(function(b){b.addEventListener("click",function(){window.print();});});
  /* bingo: theme presets */
  var theme=$('select[name="theme"]',form);
  if(theme&&data&&data.themes){theme.addEventListener("change",function(){var t=data.themes[theme.value];if(t){$('textarea[name="words"]',form).value=t.words.join("\n");$('input[name="title"]',form).value=t.title;}});}
  var mode=$$('input[name="mode"]',form);
  function modeVis(){var v=(mode.filter(function(m){return m.checked;})[0]||{}).value;$$("[data-mode]",form).forEach(function(el){el.hidden=el.dataset.mode.split(" ").indexOf(v)<0;});}
  mode.forEach(function(m){m.addEventListener("change",modeVis);});modeVis();
  /* hunt: list of places for the chosen set */
  function rebuild(){var box=$("#places",form);if(!box||!data)return;var set=data.sets[$('select[name="set"]',form).value];
    box.innerHTML=set.items.map(function(it,i){return '<label class="check"><input type="checkbox" name="loc" value="'+i+'"'+(i<set.pick?" checked":"")+"> "+esc(it.place)+"</label>";}).join("");}
  if(name==="hunt"){rebuild();$('select[name="set"]',form).addEventListener("change",function(){rebuild();draw();});}
  /* calendar: URL params */
  if(name==="calendar"){var q=new URLSearchParams(location.search);if(q.get("y"))form.year.value=q.get("y");if(q.get("m")!==null&&q.get("m")!=="")form.month.value=q.get("m");
    var saved=store("cal-events");if(saved&&!form.events.value)form.events.value=saved;form.events.addEventListener("input",function(){store("cal-events",form.events.value);});}
  draw();
});

/* static sheets (calendar month pages, home demo) */
$$("[data-print]").forEach(function(b){if(!b.closest("form"))b.addEventListener("click",function(){window.print();});});
var demo=$("#demo");
if(demo){var dd=JSON.parse($("#demo-data").textContent),cur=Object.keys(dd)[0];
  function dr(){$(".sheets",demo).innerHTML=wrap('<div class="bingo-head"><span class="s-title">'+esc(dd[cur].title)+'</span></div>'+bingoCard(dd[cur].words,5,true,"",13,false)+'<p class="s-sub" style="margin:5mm 0 0">Name: ______________________</p>'+FOOT);fit();
    var go=$("#demo-go");if(go)go.href="/bingo-card-generator/"+cur+"/";}
  $$("#demo-chips .chip").forEach(function(c){c.addEventListener("click",function(){cur=c.dataset.k;$$("#demo-chips .chip").forEach(function(o){o.setAttribute("aria-pressed",o===c);});dr();});});
  var sh=$("#demo-shuffle");if(sh)sh.addEventListener("click",dr);dr();}
fit();

/* guides: tap-to-reveal answers and tickable lists */
function flip(el,on){el.classList.toggle("on",on);el.setAttribute("aria-pressed",el.classList.contains("on"));}
$$(".rv").forEach(function(el){el.setAttribute("role","button");el.setAttribute("tabindex","0");el.setAttribute("aria-pressed","false");el.title="Tap to reveal";
  el.addEventListener("click",function(){flip(el);});el.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();flip(el);}});});
$$(".rv-all").forEach(function(b){b.addEventListener("click",function(){var list=b.nextElementSibling,open=b.getAttribute("aria-pressed")!=="true";$$(".rv",list).forEach(function(el){flip(el,open);});b.setAttribute("aria-pressed",open);b.textContent=open?"Hide the answers":"Show all the answers";});});
$$(".tick").forEach(function(list){var k="tick:"+list.dataset.key,saved=store(k)||[],boxes=$$("input",list),prog=list.previousElementSibling;
  function upd(){var on=[];boxes.forEach(function(b,i){if(b.checked)on.push(i);b.closest("li").classList.toggle("done",b.checked);});store(k,on);
    if(prog&&prog.classList.contains("tick-prog")){prog.querySelector("b").textContent=on.length+" of "+boxes.length;prog.querySelector(".bar i").style.width=(100*on.length/boxes.length)+"%";}}
  boxes.forEach(function(b,i){b.checked=saved.indexOf(i)>-1;b.addEventListener("change",upd);});
  var reset=prog&&prog.querySelector("button");if(reset)reset.addEventListener("click",function(){boxes.forEach(function(b){b.checked=false;});upd();});upd();});
})();
