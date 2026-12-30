def w(n,css,body):
    open(f'src/{n}.html','w').write(f'<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>{css}</style></head><body>{body}<div class="mark">DERBY MATCH</div></body></html>')
css='.row{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.c{background:#fff;border:3px solid #1d1a16;border-radius:18px;padding:26px 24px;text-align:center}.v{font-size:64px;font-weight:900;color:#c8102e;line-height:1.1}.t{font-size:24px;font-weight:700;line-height:1.45;margin-top:12px;min-height:105px}.s{font-size:16px;color:#8a7d66;margin-top:10px;line-height:1.4}.tip{margin-top:28px;background:#1d1a16;color:#fbf7ee;border-radius:14px;padding:18px 26px;font-size:24px;font-weight:700}.tip b{color:#e6c25a}'
w('01_numbers',css,'<h1>「飲まない人」は、<span class="red">珍しくない</span></h1><div class="sub">気にしているのは、本人だけかもしれません</div><div class="row">'
 '<div class="c"><div class="v">75.6%</div><div class="t">飲まない人の参加を<br>「まったく気にならない」</div><div class="s">オレンジページ 2025年10月<br>20歳以上の女性1,089人</div></div>'
 '<div class="c"><div class="v">46.5%</div><div class="t">ノンアル・低アルを選ぶ理由<br>1位「車の運転があるから」</div><div class="s">ファンくる<br>会員1,018人</div></div>'
 '<div class="c"><div class="v" style="font-size:50px;white-space:nowrap;padding-top:8px">約4,000万人</div><div class="t">飲まない・飲めない人など<br>（推計）</div><div class="s">スマドリ（アサヒビール・<br>電通デジタル）2022年</div></div>'
 '</div><div class="tip"><b>幹事の打ち手：</b>「飲まない人向け」と目立たせず、全員向けにさらっと選べる形にする</div>')
Q=[('お店・メニュー',['お店選びを「飲み放題」から始めている','ソフドリが ウーロン茶・オレンジ・コーラだけ','案内文に「ノンアルもあります」がない','会費が同じで、理由を説明していない']),
   ('乾杯・進行',['「とりあえず全員ビールで」と言った','乾杯が「グラス空けてください！」系','追加注文を「グラス空いてる人〜」で聞く','飲まない人が締めまでただ座っている']),
   ('盛り上がり',['ピークを「お酒が回ってから」頼み','余興が「酔ってるほど強い」ものだけ','車の人・翌朝早い人の帰る時間を知らない','二次会が「飲める人の会」だけ'])]
css='.g{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.col{background:#fff;border:3px solid #1d1a16;border-radius:16px;overflow:hidden}.col h3{background:#1d1a16;color:#e6c25a;font-size:26px;padding:12px 18px}.it{display:flex;gap:12px;padding:13px 16px;border-bottom:2px solid #eee3cc;font-size:21px;font-weight:700;line-height:1.4;align-items:flex-start}.it:last-child{border-bottom:0}.bx{width:26px;height:26px;border:3px solid #b8912f;border-radius:5px;flex:none;margin-top:2px}.n{color:#c8102e;font-weight:900;flex:none;width:44px}'
k=0;body=''
for h,its in Q:
    body+=f'<div class="col"><h3>{h}編</h3>'
    for t in its:
        k+=1;body+=f'<div class="it"><div class="bx"></div><div class="n">Q{k}</div><div>{t}</div></div>'
    body+='</div>'
w('02_check12',css,'<h1>新年会の<span class="red">「飲み会前提度」</span>セルフ診断</h1><div class="sub">当てはまったら1点。去年の会を思い出しながらどうぞ</div><div class="g">'+body+'</div>')
L=[('0〜3点','ほぼ心配なし','#b8912f','今のままでOK。案内文に「ノンアルもあります」を足せば完ぺき'),
   ('4〜7点','おしい！','#d9822b','点が入ったうち、お店・乾杯の項目から3つだけ直す'),
   ('8〜12点','お酒に丸投げ気味','#c8102e','安心して。去年のコピペなだけ。まず「盛り上がりの山」をお酒以外で1つ作る')]
css='.l{display:flex;align-items:stretch;gap:0;margin-bottom:20px;border:3px solid #1d1a16;border-radius:16px;overflow:hidden;background:#fff}.p{width:220px;flex:none;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:20px}.p .a{font-size:40px;font-weight:900}.p .b{font-size:22px;font-weight:700;margin-top:4px}.d{padding:22px 28px;font-size:27px;font-weight:700;line-height:1.5;display:flex;align-items:center}'
w('04_level',css,'<h1>何点でしたか？ <span class="red">点数別の直し方</span></h1><div class="sub">全部直さなくていい。上から3つで十分です</div>'+''.join(f'<div class="l"><div class="p" style="background:{c}"><div class="a">{a}</div><div class="b">{b}</div></div><div class="d">{d}</div></div>' for a,b,c,d in L))
W=[('案内文','ソフトドリンク・ノンアルもあります。<br>お酒は飲んでも飲まなくても、どちらでもどうぞ'),
   ('乾杯の前','グラスの中身は何でもOKです。ウーロン茶の方も、堂々と掲げてください'),
   ('追加の注文','次の飲み物を頼む人いますか？ ソフトドリンクも頼めます'),
   ('締めの前','車の方・明日早い方は、このタイミングで抜けても大丈夫です')]
css='.w{display:flex;gap:18px;margin-bottom:18px;align-items:center}.tg{background:#1d1a16;color:#e6c25a;font-size:24px;font-weight:900;width:170px;text-align:center;border-radius:12px;padding:16px 0;flex:none}.q{flex:1;background:#fff;border:3px solid #b8912f;border-radius:16px;padding:16px 24px;font-size:26px;font-weight:700;line-height:1.5}'
w('06_words',css,'<h1>コピペOK <span class="red">先回りのひと言</span></h1><div class="sub">「飲まない人向け」じゃなく、全員に向けてさらっと言うのがコツ</div>'+''.join(f'<div class="w"><div class="tg">{a}</div><div class="q">「{b}」</div></div>' for a,b in W))
