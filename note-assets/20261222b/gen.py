def w(n,css,body):
    open(f'src/{n}.html','w').write(f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{css}</style></head><body>{body}<div class="mark">DERBY MATCH</div></body></html>')
# 01 timeline
T=[('−45分','机を入口の外に置く','お店と乾杯の時間を確認／お釣りを数える',''),
   ('−30分','偉い人が来る（あるある）','先に受付→席へ。飲み物だけお店に頼む',''),
   ('−15分','ピーク。行列ができる','「払った人」「今日払う人」の2列に','on'),
   ('0分','来ていない人がいる','乾杯は時間どおり。名簿とお金は幹事が持つ',''),
   ('＋5分〜','遅れて来た人','席で受付。お釣りの「未」もここで渡す','')]
w('01_time','.r{display:flex;gap:20px;margin-bottom:14px;align-items:stretch}.t{width:150px;flex:none;background:#1d1a16;color:#e6c25a;border-radius:12px;font-size:30px;font-weight:900;display:flex;align-items:center;justify-content:center}.r.on .t{background:#c8102e;color:#fff}.c{flex:1;background:#fff;border:3px solid #1d1a16;border-radius:12px;padding:14px 24px}.r.on .c{border-color:#c8102e;border-width:5px}.a{font-size:28px;font-weight:900}.b{font-size:24px;color:#4a4033;margin-top:4px}.b:before{content:"→ ";color:#b8912f;font-weight:900}',
'<h1>受付〜乾杯、時間ごとの動き方</h1><div class="sub">いちばん混むのは開始15分前から。ここだけ人手を厚く</div>'+''.join(f'<div class="r {o}"><div class="t">{t}</div><div class="c"><div class="a">{a}</div><div class="b">{b}</div></div></div>' for t,a,b,o in T))
# 02 data
D=[('小銭・お釣りの準備に手間',64.1,1),('お釣り・金額の間違い',53.1,0),('直接催促されて気まずい',42.2,0),('ATMで引き出す必要があった',42.2,0),('領収書がなく記録が残らない',31.3,0)]
w('02_data','.r{display:flex;align-items:center;margin-bottom:20px;font-size:27px;font-weight:700}.l{width:400px;flex:none}.b{height:56px;background:#d9c795;border-radius:0 8px 8px 0;margin-right:16px}.r.on .b{background:#c8102e}.v{font-size:30px}.r.on .v{color:#c8102e;font-size:42px;font-weight:900}.src{font-size:19px;color:#6b5f4b;margin-top:22px;line-height:1.5}',
'<h1>現金の会費、困ったこと1位は「小銭・お釣り」</h1><div class="sub">現金手渡しで会費などを払った人たちが挙げた困りごと（複数回答）</div>'+''.join(f'<div class="r {"on" if o else ""}"><div class="l">{l}</div><div class="b" style="width:{v*9:.0f}px"></div><div class="v">{v}%</div></div>' for l,v,o in D)+'<div class="src">出典：ペイメントフォー「現金手渡しにおけるトラブルに関する実態調査」（2026年6月・330名）<br>※2位以下は「困った経験がある人」の回答。払う側の調査ですが、受け取る幹事にも同じことが起きます</div>')
# 03 kit
K=[('お金まわり',['千円札・5千円札を多めに','お金を入れる袋やケース','電卓（スマホでもOK）','領収書（必要な会社だけ）']),
   ('名前まわり',['部署ごとの名簿を2部','ペン2本（1本は消える）','名札・チーム番号シール','付箋（お釣り「未」のメモ用）']),
   ('その他',['会場の地図・お店の電話番号','遅刻連絡を受けるスマホ','受付の看板（紙1枚で十分）','輪ゴム・クリップ'])]
w('03_kit','.g{display:flex;gap:22px}.col{flex:1;background:#fff;border:3px solid #1d1a16;border-radius:16px;padding:22px 24px}.h{font-size:28px;font-weight:900;color:#b8912f;margin-bottom:12px}.i{font-size:24px;font-weight:700;padding:11px 0;border-bottom:2px dashed #d9c795;display:flex;gap:10px}.i:before{content:"";width:24px;height:24px;border:3px solid #1d1a16;border-radius:5px;flex:none;margin-top:4px}.col.m{border-color:#c8102e;border-width:5px}',
'<h1>受付セット、前日にこれを1つの袋へ</h1><div class="sub">いちばん効くのは千円札の枚数。会費5,000円なら1万円札5人で25,000円が出ていく</div><div class="g">'+''.join(f'<div class="col {"m" if i==0 else ""}"><div class="h">{h}</div>'+''.join(f'<div class="i">{x}</div>' for x in L)+'</div>' for i,(h,L) in enumerate(K))+'</div>')
# 04 lane
w('04_lane','.g{display:flex;gap:30px;margin-top:6px}.l{flex:1;border-radius:18px;padding:26px 30px}.a{background:#fff;border:4px solid #b8912f}.b{background:#fff;border:5px solid #c8102e}.h{font-size:34px;font-weight:900;margin-bottom:6px}.s{font-size:23px;color:#6b5f4b;margin-bottom:16px}.st{font-size:26px;font-weight:700;padding:10px 0;border-top:2px dashed #d9c795}.big{font-size:52px;font-weight:900}.ft{margin-top:24px;background:#1d1a16;color:#fbf7ee;border-radius:14px;padding:18px 26px;font-size:25px;line-height:1.6}.ft b{color:#e6c25a}',
'<h1>受付は「2列」に分けるだけで速くなる</h1><div class="sub">お金をさわる列と、さわらない列を分ける</div><div class="g"><div class="l a"><div class="h gold">A列：もう払った人</div><div class="s">事前振り込み・会社負担の人</div><div class="st">① 名簿に丸</div><div class="st">② 名札・チーム番号をわたす</div><div class="st">③ 席へ案内</div><div class="big gold">約10秒</div></div><div class="l b"><div class="h red">B列：今日払う人</div><div class="s">当日現金の人（お金は幹事が担当）</div><div class="st">① 会費を受け取る</div><div class="st">② お釣りがなければ「あとで」メモ</div><div class="st">③ 名簿に丸 → 名札をわたす</div><div class="big red">約30秒〜</div></div></div><div class="ft"><b>1万円札が続いたら：</b>先に名簿の丸つけだけ。お釣りは乾杯のあとに席まで持っていけばOK<br><span style="font-size:20px;color:#bdb3a0">※秒数は目安です</span></div>')
# 06 pay
P=[('当日の現金','誰でも払える','お釣り・行列・持ち帰りが大変','少人数・飛び入りが多い会'),
   ('事前の振り込み','当日がとにかくラク','口座を教える抵抗／確認の手間','人数が多い・会費が高め'),
   ('送金アプリ','お釣りがいらない','使っていない人がいる／会社ルール','若手中心・サークル'),
   ('会社の経費','集金そのものがない','申請の手続き・使える範囲の確認','会社が開く公式の会')]
w('06_pay','table{width:100%;border-collapse:separate;border-spacing:0 10px;font-size:22px}th{font-size:22px;color:#6b5f4b;text-align:left;padding:0 16px}td{background:#fff;padding:18px 16px;border-top:3px solid #1d1a16;border-bottom:3px solid #1d1a16;font-weight:700;line-height:1.4}td:first-child{border-left:3px solid #1d1a16;border-radius:12px 0 0 12px;font-size:27px;font-weight:900;width:240px}td:last-child{border-right:3px solid #1d1a16;border-radius:0 12px 12px 0;color:#b8912f}td.g{color:#1d1a16}td.n{color:#c8102e;font-weight:500}.ft{font-size:24px;font-weight:700;margin-top:14px}',
'<h1>集金のやり方4つ、向き不向き</h1><div class="sub">ひとつに決めすぎなくてOK。「基本は振り込み、無理な人は当日現金」でも十分</div><table><tr><th>やり方</th><th>いいところ</th><th>気になるところ</th><th>向いている会</th></tr>'+''.join(f'<tr><td>{a}</td><td class="g">◎ {b}</td><td class="n">△ {c}</td><td>{d}</td></tr>' for a,b,c,d in P)+'</table>')
# 08 memo
M=[('参加','　　人（当日キャンセル　　人）'),('集まった会費','　　　　円（名簿の丸と一致？ □）'),('1万円札の人','　　人 → 千円札は　　枚あれば足りた'),('いちばん混んだ時間','開始　　分前'),('来年やめたいこと',''),('来年もやりたいこと','')]
w('08_memo','.p{background:#fff;border:3px solid #1d1a16;border-radius:16px;padding:20px 34px}.r{display:flex;font-size:27px;font-weight:700;padding:16px 0;border-bottom:2px dashed #d9c795}.r:last-child{border:none}.k{width:300px;flex:none;color:#b8912f}.v{flex:1;color:#6b5f4b;font-weight:500}',
'<h1>受付のひきつぎメモ（来年の自分へ）</h1><div class="sub">会が終わった5分で書ける。たぶん来年も、あなたが幹事</div><div class="p">'+''.join(f'<div class="r"><div class="k">{k}</div><div class="v">{v}</div></div>' for k,v in M)+'</div>')
