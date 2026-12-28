def w(n,css,body):
    open(f'src/{n}.html','w').write(f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{css}</style></head><body>{body}<div class="mark">DERBY MATCH</div></body></html>')

# 01 溶ける時間
S=[('乾杯まで',13,'#1d1a16','#e6c25a'),('自由に使える時間 約80分',80,'#fff','#1d1a16'),('注目〜',5,'#c8102e','#fff'),('',0,'',''),]
css='''.bar{display:flex;height:130px;border:3px solid #1d1a16;border-radius:16px;overflow:hidden;margin:26px 0 10px}
.bar div{display:flex;align-items:center;justify-content:center;font-weight:900;font-size:22px;text-align:center;line-height:1.25;border-right:2px solid #fbf7ee}
.t{display:flex;justify-content:space-between;font-size:20px;color:#6b5f4b;font-weight:700;margin-bottom:30px}
.g{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.c{background:#fff;border:3px solid #1d1a16;border-radius:16px;padding:16px 22px;display:flex;gap:16px;align-items:center}
.c .m{background:#c8102e;color:#fff;font-weight:900;font-size:26px;border-radius:10px;padding:6px 10px;flex:none;width:150px;text-align:center;white-space:nowrap;font-size:24px}
.c .x{font-size:24px;font-weight:700;line-height:1.35}.c .x span{display:block;font-size:18px;color:#8a7d66;font-weight:400}
.sum{margin-top:22px;font-size:28px;font-weight:900;text-align:center}'''
bar=('<div style="width:11%;background:#1d1a16;color:#e6c25a">乾杯<br>まで</div>'
 '<div style="width:8%;background:#7a5d1c;color:#fff">料理<br>待ち</div>'
 '<div style="width:31%;background:#fff">歓談</div>'
 '<div style="width:4%;background:#c8102e;color:#fff;font-size:16px">注<br>目</div>'
 '<div style="width:15%;background:#fff">企画</div>'
 '<div style="width:4%;background:#c8102e;color:#fff;font-size:16px">注<br>目</div>'
 '<div style="width:19%;background:#fff">歓談</div>'
 '<div style="width:8%;background:#b8912f;color:#fff;border:0">締め<br>写真</div>')
C=[('10〜15分','乾杯までの挨拶と段取り','「グラスお持ちですか〜」込み'),('約10分','料理とドリンクが行き渡るまで','そのあいだ、だいたい静か'),('5分×2回','「ちょっと注目〜」','企画や表彰の前に毎回かかる'),('約10分','締めの挨拶と集合写真','「もう1枚いきまーす」込み')]
w('01_melt',css,'<h1>2時間のうち、<span class="red">勝手に溶ける40分</span></h1><div class="sub">19:00〜21:00の会の目安。赤や黒の部分は、何もしなくても消えていきます</div>'
  f'<div class="bar">{bar}</div><div class="t"><span>19:00</span><span>20:00</span><span>21:00</span></div>'
  '<div class="g">'+''.join(f'<div class="c"><div class="m">{m}</div><div class="x">{a}<span>{b}</span></div></div>' for m,a,b in C)+'</div>'
  '<div class="sum">自由に使えるのは、だいたい<span class="red">80分</span>。最初から進行表に書いておく</div>')

# 02 人数別
P=[('20人','居酒屋の個室・会議室',[('19:00','乾杯（挨拶1人）',0),('19:05','歓談',0),('19:40','席替え 1回',1),('19:45','余興 15分',1),('20:00','歓談',0),('20:45','締め・写真',0),('21:00','解散',2)]),
   ('60人','宴会場・貸切',[('19:00','開会・挨拶・乾杯',0),('19:10','歓談①',0),('19:40','企画① 15分',1),('19:55','歓談②',0),('20:25','企画② 15分',1),('20:40','締め・写真',0),('21:00','解散',2)]),
   ('150人','ホテルの宴会場など',[('18:30','受付',0),('19:05','開会（5分押し前提）',1),('19:20','歓談①',0),('19:55','表彰 or 企画 20分',1),('20:15','歓談②',0),('20:40','締め・写真 15分',0),('21:00','解散',2)])]
css='''.row{display:flex;gap:18px}.col{flex:1;background:#fff;border:3px solid #1d1a16;border-radius:18px;overflow:hidden}
.hd{background:#1d1a16;color:#e6c25a;padding:12px 20px}.hd b{font-size:38px;font-weight:900}.hd span{font-size:19px;color:#fbf7ee;margin-left:10px}
.it{display:flex;gap:12px;padding:11px 18px;border-bottom:2px solid #efe6d1;font-size:23px;align-items:center}
.it .tm{font-weight:900;color:#b8912f;width:72px;flex:none;font-size:22px}.it.k1{background:#fff3f0;font-weight:900;color:#c8102e}.it.k2{background:#fbf0d2;font-weight:900}
.ft{display:flex;gap:18px;margin-top:16px}.ft div{flex:1;font-size:20px;font-weight:700;line-height:1.4;padding:0 6px}'''
w('02_table',css,'<h1>人数別・新年会の進行表 <span class="red">3パターン</span></h1><div class="sub">19時スタート・2時間の目安。赤い行が「山場」と「時間がブレやすいところ」</div><div class="row">'
  +''.join(f'<div class="col"><div class="hd"><b>{n}</b><span>{v}</span></div>'+''.join(f'<div class="it k{k}"><span class="tm">{t}</span>{x}</div>' for t,x,k in L)+'</div>' for n,v,L in P)
  +'</div><div class="ft"><div>コツ：席替えを1回入れる。同じ3人で終わらせない</div><div>コツ：企画は前半と後半に1つずつ置く</div><div>コツ：司会とは別に「時間係」を1人</div></div>')

# 03 5列テンプレ
H=['時刻','やること','担当','必要なもの','押したら']
R=[('19:00','開会・乾杯','司会／部長','マイク2本','そのまま'),('19:40','企画① チーム対抗クイズ','司会','問題用紙・ペン','問題数を減らす'),('20:25','表彰','司会／社長','賞状・景品','名前だけ読む'),('20:45','締めの挨拶','本部長','マイク','<b class="red">動かさない</b>')]
css='''table{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:3px solid #1d1a16;border-radius:18px;overflow:hidden}
th,td{font-size:24px;padding:15px 16px;text-align:left;border-bottom:2px solid #e5dcc6;line-height:1.35}
th{background:#1d1a16;color:#e6c25a;font-size:26px}th:last-child{background:#c8102e;color:#fff}td:last-child{background:#fff3f0;font-weight:700}
td:first-child{font-weight:900;color:#b8912f;width:110px}tr:last-child td{border-bottom:0}
.empty td{height:58px}.note{margin-top:18px;font-size:22px;font-weight:700}'''
w('03_cols',css,'<h1>進行表は<span class="red">5列</span>で作ると、当日迷わない</h1><div class="sub">いちばん効くのは右端の「押したら」。本番中に考えなくて済みます</div><table><tr>'
  +''.join(f'<th>{h}</th>' for h in H)+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in R)
  +'<tr class="empty">'+'<td></td>'*5+'</tr></table><div class="note">※時刻は開始だけ書けばOK。終わりの時刻は、次の行の開始がかわりになります</div>')

# 04 削る順番
O=[('1','歓談の後半を5分短く','いちばん気づかれにくい','#e6c25a'),('2','余興の問題数を減らす','5問→3問でも盛り上がりは残る','#e6c25a'),('3','表彰の読み上げを名前だけに','コメントは賞状に書いておく','#e6c25a'),('最後','締めの挨拶と解散時刻','ここは最後まで守る','#c8102e')]
css='''.st{display:flex;flex-direction:column;gap:14px}.s{display:flex;align-items:center;gap:20px;background:#fff;border:3px solid #1d1a16;border-radius:16px;padding:16px 24px}
.s .n{width:92px;height:70px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:900;flex:none}
.s .a{font-size:30px;font-weight:900}.s .b{font-size:21px;color:#6b5f4b;margin-top:2px}
.s.keep{border-color:#c8102e;background:#fff3f0}'''
w('04_cut',css,'<h1>時間が押したら、<span class="red">削る順番</span>はこれ</h1><div class="sub">偉い人の挨拶はだいたい長くなる。押すのは前提で、先に決めておく</div><div class="st">'
  +''.join(f'<div class="s{" keep" if n=="最後" else ""}"><div class="n" style="background:{c};color:{"#fff" if n=="最後" else "#1d1a16"}">{n}</div><div><div class="a">{a}</div><div class="b">{b}</div></div></div>' for n,a,b,c in O)+'</div>')

# 06 カンペ
K=[('あと5分','#1d1a16','#e6c25a','挨拶の途中で、そっと見せる'),('あと1分','#c8102e','#fff','「まとめに入ってください」の合図'),('拍手で締め','#b8912f','#fff','司会が次へ進むときの合図')]
css='.row{display:flex;gap:22px;margin-top:6px}.k{flex:1}.p{height:300px;border-radius:18px;display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:900;border:3px solid #1d1a16}.d{font-size:22px;font-weight:700;margin-top:14px;text-align:center}.n{margin-top:30px;font-size:22px;color:#6b5f4b;text-align:center}'
w('06_card',css,'<h1>時間係の「カンペ」3枚セット</h1><div class="sub">A4に大きく書くだけ。マイクを持っている人にも、角を立てずに伝わります</div><div class="row">'
  +''.join(f'<div class="k"><div class="p" style="background:{b};color:{c}">{t}</div><div class="d">{d}</div></div>' for t,b,c,d in K)
  +'</div><div class="n">スマホの画面に表示してもOK。暗い会場なら紙より見やすいことも</div>')
