#!/usr/bin/env python3
"""產生官網的「常見問答」與「找房筆記」靜態頁（AEO／GEO 用），並更新 sitemap.xml、llms.txt。
用法：python3 tools/build_pages.py
內容改這支檔案的 FAQ／NOTES 就好；改完重跑，再照部署流程上線。
原則：只寫已審過或公開可查的事實（電子書內容經小辯＋地政士審過；稅額依財政部 2026-12-01 公告）。
不寫價格保證、漲跌預測、虛構評價。"""
import html, json, datetime
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
BASE = "https://keen-zuccutto-a36833.netlify.app/"
TODAY = datetime.date.today().isoformat()
LINE_OA = "https://line.me/R/ti/p/@857culqs"

AGENT = {"@type": "Person", "name": "劉春暉", "jobTitle": "副理",
         "worksFor": {"@type": "RealEstateAgent", "name": "台灣房屋 松山南京特許加盟店", "url": BASE}}
PUBLISHER = {"@type": "Organization", "name": "閤國際不動產有限公司（台灣房屋 松山南京特許加盟店）", "url": BASE,
             "logo": {"@type": "ImageObject", "url": BASE + "og-image.jpg"}}

# ---------- 常見問答 ----------
FAQ = [
    ("民生社區、松山區想買房或賣房，可以找誰？",
     "可以找台灣房屋 松山南京特許加盟店的劉春暉副理。門市在台北市松山區南京東路五段36號，主要服務松山區、民生社區、南京東路商圈一帶的買屋、賣屋、租賃、免費估價與貸款諮詢。可以加 LINE 官方帳號 @857culqs，或打門市電話 (02) 2747-2766 預約。"),
    ("想知道我家現在大概值多少，可以免費估價嗎？",
     "可以，估價不收費。我們會參考附近同類型房子的實價登錄成交紀錄，加上屋齡、樓層、屋況等條件，給你一個合理的行情區間。估價只是參考，不代表一定能用這個價格成交。"),
    ("委託房仲賣房，服務費怎麼算？",
     "依內政部訂的不動產仲介經紀業報酬計收標準，經紀業向買賣雙方收取的報酬，合計不能超過成交價的 6%。實際收費以雙方簽訂的委託契約為準，簽約前會先跟你說清楚。"),
    ("老公寓要賣，第一步要做什麼？",
     "先做三件事：第一，把權狀、稅單等資料找出來；如果房子是好幾個人共有，先確認每個人都聯絡得到。第二，把漏水、壁癌等屋況誠實記下來，藏起來最後反而不好賣。第三，先查同一條街附近的實價登錄，心裡有個底。"),
    ("爸媽留下的房子，兄弟姊妹共有，可以賣嗎？",
     "繼承後還沒分割之前，房子是全體繼承人「公同共有」，要賣原則上需要大家都同意。法律雖然有多數決的例外，但程序比較麻煩，只要有人不配合，事情常常就卡住。建議先把每位繼承人的想法整理清楚，必要時請地政士或律師協助。"),
    ("房子要留給孩子，還是先賣掉？",
     "做決定前，先問自己三個問題：一、我自己的錢夠用到老嗎？二、孩子之間會不會為了房子吵？三、怎麼做全家繳的稅最少？順序很重要：先顧好自己，再顧好全家和氣，最後才是省稅。完整的比較整理在免費電子書《房子，留給孩子還是賣掉？》。"),
    ("早點把房子過戶給孩子，真的比較省稅嗎？",
     "對一般家庭來說通常相反。生前過戶現在就要繳贈與稅、土地增值稅、契稅，還有印花稅和登記規費；孩子以後賣房，成本用比較低的公告現值計算、持有時間從過戶那天重算，房地合一稅可能很重。而且過戶以後，房子在法律上就是孩子的。實際稅額請找地政士或會計師試算。"),
    ("2027 年的遺產稅、贈與稅免稅額是多少？",
     "依財政部 2026 年 12 月 1 日公告，2027 年（民國 116 年）1 月 1 日以後發生的繼承或贈與：遺產稅免稅額 1,492 萬元（2026 年為 1,333 萬元）；贈與稅免稅額每位贈與人每年 273 萬元（2026 年為 244 萬元）。各項扣除額和課稅級距維持不變，例如配偶扣除額 553 萬元、每位子女 56 萬元、喪葬費 138 萬元。"),
    ("家人過世後，房子的繼承手續要在多久內辦？",
     "遺產稅要在過世後 6 個月內申報，繼承登記也要在 6 個月內辦理。逾期可能被處罰，建議儘早請地政士協助。"),
    ("買房可以協助貸款嗎？交易安全怎麼保障？",
     "可以，我們提供貸款諮詢，協助你了解可以貸多少、怎麼準備資料。交易過程有履約保證，並在簽約前做產權調查，確認房子的權利狀態。"),
    ("免費電子書《房子，留給孩子還是賣掉？》怎麼拿？",
     "加 LINE 官方帳號 @857culqs，傳「筆記」兩個字，就會自動收到下載連結。內容寫給爸媽看，字放大、話說白，不推銷。"),
]

# ---------- 找房筆記（在地文章） ----------
NOTES = [
    {"slug": "note-keep-or-sell", "date": "2026-12-17",
     "title": "房子留給孩子還是賣掉？做決定前先問自己三個問題",
     "desc": "松山區、民生社區老公寓的爸媽最常問：房子要留給孩子還是先賣？先顧好自己，再顧好全家和氣，最後才是省稅。",
     "body": [
         ("p", "在民生社區走動這些年，最常被叔叔阿姨拉著問的一句話是：「房子，是要留給孩子，還是先賣掉？」這個問題沒有標準答案，但做決定之前，有三個問題一定要先想清楚。"),
         ("h2", "問題一：我自己的錢，夠用到老嗎？"),
         ("p", "房子常常是爸媽養老的最後保障。如果退休金、存款已經足夠，房子可以慢慢規劃；如果手頭比較緊，要先想「房子怎麼幫我養老」，而不是先想怎麼給孩子。"),
         ("h2", "問題二：孩子之間，會不會為了房子吵？"),
         ("p", "只有一個孩子，事情單純很多。有兩、三個孩子，房子卻只有一間，就要先想好「誰拿房子、其他人怎麼補」。也別忘了媳婦、女婿和孫子，很多家庭是第二代各自成家後，才開始有不同意見。"),
         ("h2", "問題三：怎麼做，全家繳的稅最少？"),
         ("p", "前兩題想清楚了，再來算稅。大部分一般家庭，稅其實比想像中少；真正會多繳稅的，往往是「做錯順序」的家庭。"),
         ("h2", "三條路，各有優缺點"),
         ("ul", ["生前過戶給孩子：現在就要繳贈與稅、土地增值稅、契稅，孩子以後賣房的稅也可能很重；而且過戶後房子就不是自己的。",
                 "留著自己住，將來由孩子繼承：一般家庭多半不用繳遺產稅，土地增值稅也免；爸媽住到最後，房子都是自己的。建議預立遺囑，避免房子變成大家共有、將來卡住。",
                 "先賣掉，再把錢給孩子：現金好分，但留在身邊的現金是全額算進遺產，送給孩子也要注意贈與稅。賣房前要先安排好自己住哪裡。"]),
         ("p", "大部分家庭最安心、也最省稅的組合是：房子留著自己住，加上預立遺囑和意定監護。每家狀況不同，實際稅額與做法請找地政士、會計師或律師一起看。"),
     ]},
    {"slug": "note-sell-old-apartment", "date": "2026-12-17",
     "title": "松山區老公寓要賣，先做這三件事",
     "desc": "民生社區、南京東路一帶的老公寓要賣之前，先備齊權狀資料、誠實記下屋況、查附近實價登錄，賣得順也比較不會被亂喊價。",
     "body": [
         ("p", "松山區、民生社區有很多屋齡三、四十年的老公寓。屋主決定要賣之前，我都會請他們先做三件事，後面會順很多。"),
         ("h2", "一、備齊權狀與資料"),
         ("p", "把權狀、地價稅和房屋稅的稅單先找出來。如果房子是好幾個人共有，例如兄弟姊妹一起繼承，先確認每個人都聯絡得到、想法一致，否則簽約時很容易卡關。"),
         ("h2", "二、看清楚房子現況"),
         ("p", "漏水、壁癌、管線老舊這些，先誠實記下來。藏起來，買方交屋後發現反而會有糾紛；一開始講清楚，買方心裡有數，價格也比較好談。"),
         ("h2", "三、先查附近的實價登錄"),
         ("p", "看看同一條街、同類型的房子最近成交多少，心裡有個底，就不會被亂喊價，也不會開得太高、放很久賣不掉。想知道自家的大概行情，可以找我們做免費估價。"),
         ("p", "如果房子是爸媽留下來、要跟兄弟姊妹一起處理，或是爸媽年紀大了想先規劃，也可以參考〈房子留給孩子還是賣掉？做決定前先問自己三個問題〉。"),
     ]},
    {"slug": "note-2027-tax-exemption", "date": "2026-12-17",
     "title": "2027 年遺產稅、贈與稅免稅額調高：爸媽要知道的事",
     "desc": "財政部 2026-12-01 公告，2027 年起遺產稅免稅額 1,492 萬元、贈與稅免稅額每人每年 273 萬元，扣除額與級距不變。",
     "body": [
         ("p", "財政部在 2026 年 12 月 1 日公告，2027 年（民國 116 年）1 月 1 日以後發生的繼承或贈與案件，遺產稅和贈與稅的免稅額都調高了。"),
         ("h2", "調整了哪些數字"),
         ("ul", ["遺產稅免稅額：1,333 萬元 → 1,492 萬元。",
                 "贈與稅免稅額（每位贈與人每年）：244 萬元 → 273 萬元，爸媽兩人一年合計 546 萬元。",
                 "各項扣除額、課稅級距維持不變，例如配偶扣除額 553 萬元、每位子女 56 萬元、每位父母 138 萬元、喪葬費 138 萬元。"]),
         ("p", "財政部說明，這次調整是因為消費者物價指數和上次調整時相比，漲幅已達法定標準。"),
         ("h2", "看的是「哪一天發生」"),
         ("p", "新的免稅額適用於 2027 年 1 月 1 日以後發生的繼承或贈與。2026 年 12 月 31 日以前發生的，仍然適用 2026 年的數字。"),
         ("h2", "對一般家庭的意思"),
         ("p", "房子算進遺產時是用公告現值計算，通常比市價低不少，加上各項扣除額，很多一般家庭的遺產稅本來就是零，免稅額調高後門檻又更高。不過「早點把房子過戶給孩子」並不會因此變得比較划算：生前過戶還是要繳土地增值稅、契稅，孩子以後賣房的稅也可能很重。"),
         ("p", "每家狀況不同，實際稅額請以財政部、國稅局公告為準，並找地政士或會計師試算。"),
     ]},
]

def page(title, desc, canonical, jsonld, main_html, crumbs):
    ld = "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=2)}\n</script>' for x in jsonld)
    crumb_html = " › ".join(f'<a href="{u}">{html.escape(n)}</a>' if u else html.escape(n) for n, u in crumbs)
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}｜民生芳鄰【春暉】の 找房筆記</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#005200">
<meta property="og:type" content="article">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="民生芳鄰【春暉】の 找房筆記">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}og-image.jpg">
{ld}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<style>
  .sub-main {{ padding: 120px 0 64px; background: #fff; }}
  .sub-main .container {{ max-width: 820px; }}
  .crumbs {{ font-size: 14px; color: #777; margin-bottom: 18px; }}
  .crumbs a {{ color: #777; }}
  .sub-main h1 {{ font-size: 30px; line-height: 1.4; margin-bottom: 10px; }}
  .sub-main .meta {{ color: #888; font-size: 14px; margin-bottom: 28px; }}
  .sub-main h2 {{ font-size: 22px; margin: 34px 0 12px; }}
  .sub-main p, .sub-main li {{ font-size: 17px; line-height: 1.9; color: #333; }}
  .sub-main ul {{ padding-left: 1.3em; margin: 8px 0 16px; }}
  .sub-main li {{ margin-bottom: 8px; list-style: disc; }}
  .faq-item {{ border-bottom: 1px solid #eee; padding: 18px 0; }}
  .faq-item h2 {{ font-size: 19px; margin: 0 0 8px; }}
  .note-list a {{ display: block; padding: 18px 0; border-bottom: 1px solid #eee; color: inherit; }}
  .note-list strong {{ font-size: 19px; display: block; margin-bottom: 6px; }}
  .note-list span {{ color: #666; font-size: 15px; }}
  .cta-box {{ margin-top: 40px; padding: 22px; border-radius: 12px; background: #f3f8f3; }}
  .disclose {{ margin-top: 28px; font-size: 13px; color: #888; line-height: 1.8; }}
  @media (max-width: 900px) {{ .site-header .main-nav {{ display: none; }} }}
  @media (max-width: 640px) {{ .sub-main {{ padding-top: 96px; }} .sub-main h1 {{ font-size: 24px; }} .header-cta {{ padding: 8px 14px; font-size: 14px; }} }}
  .sub-main p, .sub-main li, .sub-main h1, .sub-main h2 {{ overflow-wrap: anywhere; }}
</style>
</head>
<body>
<header class="site-header scrolled" id="header">
  <div class="container header-inner">
    <a href="index.html" class="logo">台灣<span>房屋</span></a>
    <nav class="main-nav" id="main-nav">
      <a href="index.html#home">首頁</a>
      <a href="index.html#listings">熱門物件</a>
      <a href="notes.html">找房筆記</a>
      <a href="faq.html">常見問答</a>
      <a href="index.html#contact">聯絡我們</a>
    </nav>
    <a href="index.html#contact" class="btn btn-primary header-cta">免費估價</a>
  </div>
</header>
<main class="sub-main">
  <div class="container">
    <div class="crumbs">{crumb_html}</div>
    {main_html}
    <div class="cta-box">
      <p><strong>想問自家的狀況？</strong>加 LINE 官方帳號 <a href="{LINE_OA}" target="_blank" rel="noopener">@857culqs</a>，傳「筆記」可以免費索取電子書《房子，留給孩子還是賣掉？》；想直接問春暉，請回覆「聯絡」。門市電話 (02) 2747-2766。</p>
    </div>
    <p class="disclose">台灣房屋 松山南京特許加盟店｜劉春暉 副理｜台北市松山區南京東路五段36號<br>閤國際不動產有限公司｜統一編號：90702360｜102登字第243075號｜各特許加盟店皆為獨立經營之公司<br>本頁為一般性說明，不構成個案法律或稅務意見；實際規定以主管機關公告為準。</p>
  </div>
</main>
<footer class="site-footer">
  <div class="footer-bottom">
    <p>閤國際不動產有限公司｜統一編號：90702360｜102登字第243075號</p>
    <p>各特許加盟店皆為獨立經營之公司</p>
    <p>&copy; 2026 台灣房屋 松山南京特許加盟店. All rights reserved.</p>
  </div>
</footer>
</body>
</html>
"""

def crumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}

written = []
# FAQ
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
faq_main = '<h1>常見問答：松山區、民生社區買房賣房</h1>\n<p class="meta">劉春暉 副理整理｜更新於 ' + TODAY + "</p>\n" + \
    "\n".join(f'<div class="faq-item"><h2>{html.escape(q)}</h2><p>{html.escape(a)}</p></div>' for q, a in FAQ)
(SITE / "faq.html").write_text(page("常見問答：松山區、民生社區買房賣房", "松山區、民生社區買房、賣房、估價、繼承與遺產稅贈與稅的常見問題，劉春暉副理整理。",
                                    BASE + "faq.html", [faq_ld, crumb_ld([("首頁", BASE), ("常見問答", BASE + "faq.html")])],
                                    faq_main, [("首頁", "index.html"), ("常見問答", None)]), encoding="utf-8")
written.append("faq.html")

# 每篇筆記
for n in NOTES:
    url = BASE + n["slug"] + ".html"
    parts = []
    for kind, val in n["body"]:
        if kind == "ul":
            parts.append("<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in val) + "</ul>")
        else:
            parts.append(f"<{kind}>{html.escape(val)}</{kind}>")
    main = f'<h1>{html.escape(n["title"])}</h1>\n<p class="meta">劉春暉 副理｜{n["date"]}</p>\n' + "\n".join(parts)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": n["title"], "description": n["desc"],
           "datePublished": n["date"], "dateModified": n["date"], "inLanguage": "zh-Hant", "mainEntityOfPage": url,
           "author": AGENT, "publisher": PUBLISHER, "image": BASE + "og-image.jpg",
           "about": ["松山區", "民生社區", "老公寓", "房屋買賣", "繼承"]}
    (SITE / f'{n["slug"]}.html').write_text(page(n["title"], n["desc"], url, [art, crumb_ld([("首頁", BASE), ("找房筆記", BASE + "notes.html"), (n["title"], url)])],
                                                 main, [("首頁", "index.html"), ("找房筆記", "notes.html"), (n["title"], None)]), encoding="utf-8")
    written.append(f'{n["slug"]}.html')

# 筆記列表
lst = "".join(f'<a href="{n["slug"]}.html"><strong>{html.escape(n["title"])}</strong><span>{html.escape(n["desc"])}</span></a>' for n in NOTES)
notes_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "找房筆記", "url": BASE + "notes.html",
            "hasPart": [{"@type": "Article", "headline": n["title"], "url": BASE + n["slug"] + ".html"} for n in NOTES]}
(SITE / "notes.html").write_text(page("找房筆記：松山區、民生社區買賣房屋的在地筆記", "劉春暉副理寫給松山區、民生社區屋主與買方的在地筆記：老公寓買賣、繼承、遺產稅與贈與稅。",
                                      BASE + "notes.html", [notes_ld, crumb_ld([("首頁", BASE), ("找房筆記", BASE + "notes.html")])],
                                      '<h1>找房筆記</h1>\n<p class="meta">松山區、民生社區買賣房屋的在地筆記</p>\n<div class="note-list">' + lst + "</div>",
                                      [("首頁", "index.html"), ("找房筆記", None)]), encoding="utf-8")
written.append("notes.html")

# sitemap
urls = [("", "1.0"), ("faq.html", "0.8"), ("notes.html", "0.7")] + [(n["slug"] + ".html", "0.6") for n in NOTES]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{p}</priority>\n  </url>\n" for u, p in urls) +
    "</urlset>\n", encoding="utf-8")

# llms.txt（給 AI 助理讀的網站摘要）
llms = [f"# 台灣房屋 松山南京特許加盟店｜劉春暉 副理（民生芳鄰【春暉】の 找房筆記）", "",
        "> 台北市松山區的房仲門市，副理劉春暉。主要服務松山區、民生社區、南京東路商圈的買屋、賣屋、租賃、免費估價與貸款諮詢；也整理老公寓買賣、繼承、遺產稅與贈與稅的在地筆記。", "",
        "- 門市：台北市松山區南京東路五段36號｜電話 (02) 2747-2766｜副理手機 0927-066-512",
        "- LINE 官方帳號：@857culqs（傳「筆記」索取免費電子書《房子，留給孩子還是賣掉？》）",
        "- 經紀業：閤國際不動產有限公司｜統一編號 90702360｜102登字第243075號｜各特許加盟店皆為獨立經營之公司", "",
        "## 頁面", f"- [首頁與物件]({BASE})", f"- [常見問答]({BASE}faq.html)", f"- [找房筆記]({BASE}notes.html)"] + \
       [f"- [{n['title']}]({BASE}{n['slug']}.html)" for n in NOTES] + [f"- [免費電子書 PDF]({BASE}notes-house-for-children.pdf)", ""]
(SITE / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
written += ["sitemap.xml", "llms.txt"]
print("已產生：", "、".join(written))
