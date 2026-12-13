#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TreeBytheStream 아카이브 — 정적 index.html 생성기
사용: python3 build.py
입력: data/word-389.json (오늘의 말씀 대본),
      data/songs.json (찬양 목록), data/words.json (지난 말씀 목록)
출력: index.html

공개 범위: 유튜브 본편 영상(+쇼츠)과 TreeBytheStream 찬양만 담습니다.
심화 QT 묵상은 공개 사이트에서 빼고 개인 메일·드라이브에만 둡니다.
"""
import json
import os
import html

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda *p: os.path.join(HERE, *p)

load = lambda name: json.load(open(D("data", name), encoding="utf-8"))

word = load("word-389.json")
songs = load("songs.json")
words = load("words.json")

YEAR = "2026"


# ---------- helpers ----------
def esc(t):
    return html.escape(t, quote=False)


def render_script(sections):
    out = []
    for sec in sections:
        head = sec["head"]
        cls = "prayer" if head == "주기도문" else ""
        out.append(f'<section class="script-block">')
        out.append(f'<h5 class="script-head">{esc(head)}</h5>')
        out.append(f'<div class="script-lines {cls}">')
        for line in sec["lines"]:
            out.append(f"<p>{line}</p>")
        out.append("</div></section>")
    return "\n".join(out)

BOOKS = ["시편", "이사야", "히브리서", "고린도후서", "여호수아", "잠언", "마태복음", "베드로전서", "요한계시록"]
BOOK_CHIPS = "".join(
    f'<button class="chip chip-sm" data-book="{b}" type="button">{b}</button>' for b in BOOKS)

# ---------- 오늘의 말씀 ----------
verse = ("두려워하지 말라 내가 너와 함께 함이니라<br>"
         "놀라지 말라 나는 네 하나님이 됨이니라<br>"
         "내가 너를 굳세게 하리라 참으로 너를 도와 주리라<br>"
         "참으로 나의 의로운 오른손으로 너를 붙들리라")
featured_tags = "이사야"
DAY = 389
DATE = "2026-12-14"
MAIN_ID = "-eIHfk64WcM"
SHORT_ID = "Xg8zPmQDx_s"

featured = f"""
<article class="card card-featured" data-cat="word" data-books="{featured_tags}">
  <header class="feat-head">
    <p class="eyebrow"><span class="dot"></span>오늘의 말씀 · {DAY}일차</p>
    <h2 class="feat-title">{esc(word['title'])}</h2>
    <p class="feat-ref">{word['ref']} <span class="sep">·</span> {DATE} <span class="sep">·</span> 본편 + 쇼츠</p>
    <blockquote class="verse">
      <p class="verse-text">{verse}</p>
      <cite>{word['ref']} · 개역한글</cite>
    </blockquote>
  </header>

  <div class="feat-grid">
    <div class="feat-media">
      <div class="video" data-yt="{MAIN_ID}" data-title="주기도문과 말씀 {DAY}일차 본편">
        <img src="https://i.ytimg.com/vi/{MAIN_ID}/maxresdefault.jpg"
             onerror="this.src='https://i.ytimg.com/vi/{MAIN_ID}/hqdefault.jpg'"
             alt="{DAY}일차 본편 영상 썸네일" loading="lazy">
        <button class="play" type="button" aria-label="{DAY}일차 본편 영상 재생">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>
        </button>
      </div>
      <div class="feat-links">
        <a class="btn btn-ghost" href="https://youtu.be/{MAIN_ID}" target="_blank" rel="noopener">본편 보기</a>
        <a class="btn btn-ghost" href="https://youtube.com/shorts/{SHORT_ID}" target="_blank" rel="noopener">쇼츠 보기</a>
      </div>
      <aside class="daily-line">
        <p class="dl-label">오늘의 한 줄</p>
        <p class="dl-text">"두려워하지 말라 내가 너와 함께 함이니라<br>참으로 나의 의로운 오른손으로 너를 붙들리라"</p>
        <p class="dl-note">두려움이 가시는 날을 기다리지 말고, 두려운 그 자리에서 손을 잡아 달라고 기도해 보세요.</p>
      </aside>
    </div>

    <div class="feat-body">
      <p class="feat-desc">두려움은 상황의 크기만큼이 아니라 혼자라는 느낌만큼 커집니다.
      '두려워하지 말라'는 막연한 격려가 아니라 근거가 있는 명령이고, 그 근거는 '내가 너와 함께 함이니라'입니다.
      '붙들리라'는 지켜보는 정도가 아니라 손을 잡아 일으켜 세우신다는 뜻입니다.
      그래서 이 말씀은 "두려움이 없어질 때까지 기다리라"가 아니라 "두려운 그 자리에서 내 손을 잡아 달라"는 기도로 우리를 초대합니다.</p>

      <div class="feat-actions">
        <details class="fold">
          <summary><span>대본 전문</span><span class="fold-hint">{len(word['sections'])}개 장면</span></summary>
          <div class="fold-body">{render_script(word['sections'])}</div>
        </details>
      </div>
    </div>
  </div>
</article>
"""

# ---------- 찬양 카드 ----------
STATUS_CLASS = {"released": "is-done", "soon": "is-soon", "plan": "is-plan"}


def lyric_html(lines):
    if not lines:
        return ""
    parts = []
    for label, text in lines:
        parts.append(f'<div class="lyric"><span class="lyric-label">{esc(label)}</span>'
                     f'<p>{text.replace(chr(10), "<br>")}</p></div>')
    return ('<details class="fold fold-lyric"><summary><span>가사 한 대목</span>'
            f'<span class="fold-hint">{len(lines)}개 절</span></summary>'
            f'<div class="fold-body lyric-body">{"".join(parts)}</div></details>')


def book_of(s):
    for b in BOOKS:
        if b in s["tags"]:
            return b
    return ""


cards = []
for s in songs["items"]:
    cat = "project" if s["status"] == "plan" else "praise"
    books = " ".join(s["tags"])
    listen = ""
    if s["suno"]:
        listen = (f'<a class="song-link" href="{s["suno"]}" target="_blank" rel="noopener">'
                  f'Suno 제작 기록(비공개) <span aria-hidden="true">↗</span></a>')
    meta_bits = [b for b in [s["length"], s["model"], s["created"]] if b]
    meta = ' <span class="sep">·</span> '.join(meta_bits)
    cards.append(f"""
<article class="card card-song" data-cat="{cat}" data-books="{books}">
  <div class="song-top">
    <span class="badge {STATUS_CLASS[s['status']]}">{esc(s['statusLabel'])}</span>
    <span class="song-verse">{esc(s['scripture'])}</span>
  </div>
  <h3 class="song-title">{esc(s['title'])}</h3>
  <p class="song-en">{esc(s['en'])}</p>
  <p class="song-mood">{esc(s['mood'])}</p>
  <div class="song-scrip"><span>{esc(s['scriptureText'])}</span></div>
  <p class="song-med">{esc(s['meditation'])}</p>
  {lyric_html(s['lyrics'])}
  <div class="song-foot">
    <p class="song-status">{esc(s['statusDetail'])}</p>
    {listen}
  </div>
  {f'<p class="song-meta">{meta}</p>' if meta else ''}
</article>""")

# ---------- 지난 말씀 ----------
past_cards = []
for v in words["recent"]:
    past_cards.append(f"""
<a class="past" href="https://youtu.be/{v['id']}" target="_blank" rel="noopener" data-cat="word" data-books="{esc(v['ref'].split(' ')[0][:2] if False else '')}{esc(v['ref'])}">
  <span class="past-thumb">
    <img src="https://i.ytimg.com/vi/{v['id']}/mqdefault.jpg" alt="" loading="lazy">
    <span class="past-day">{v['day']}</span>
  </span>
  <span class="past-body">
    <span class="past-ref">{esc(v['ref'])} <span class="past-kind">{esc(v['kind'])}</span></span>
    <span class="past-title">{esc(v['title'])}</span>
    <span class="past-date">{v['date']}</span>
  </span>
</a>""")

songs_count = len([s for s in songs["items"] if s["status"] != "plan"])
soon_count = len([s for s in songs["items"] if s["status"] == "soon"])

HTML = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TreeBytheStream — 매일의 말씀과 찬양 아카이브</title>
<meta name="description" content="주기도문과 말씀 {DAY}일, 그리고 성경 구절에서 시작한 찬양들. TreeBytheStream의 개인 신앙 아카이브.">
<meta property="og:title" content="TreeBytheStream — 매일의 말씀과 찬양 아카이브">
<meta property="og:description" content="시냇가에 심은 나무가 철을 따라 열매를 맺습니다. 매일의 말씀과 노래를 한자리에 모았습니다.">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700&family=Noto+Sans+KR:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' fill='%231E4D3B'/%3E%3Ctext y='72' x='50' text-anchor='middle' font-size='56' fill='%23ECB641' font-family='serif'%3ET%3C/text%3E%3C/svg%3E">
</head>
<body id="top">
<a class="skip" href="#main">본문으로 건너뛰기</a>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#top" aria-label="TreeBytheStream 홈">
      <svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true">
        <path class="m-leaf" d="M24 30V14"/>
        <path class="m-leaf" d="M24 22c0-6-4-9-9-9 0 6 4 9 9 9z"/>
        <path class="m-leaf" d="M24 26c0-6 4-10 10-10 0 6-4 10-10 10z"/>
        <path class="m-stream" d="M6 34c5-3 9-3 14 0s9 3 14 0 6-2 8-1"/>
        <path class="m-stream thin" d="M6 40c5-3 9-3 14 0s9 3 14 0 6-2 8-1"/>
      </svg>
      <span class="brand-text">
        <span class="brand-name">TreeBytheStream</span>
        <span class="brand-sub">말씀 · 찬양 아카이브</span>
      </span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">
      <a href="#today">오늘의 말씀</a>
      <a href="#praise">찬양</a>
      <a href="#past">지난 말씀</a>
      <a class="nav-yt" href="https://www.youtube.com/@Sunlit_namu" target="_blank" rel="noopener">YouTube ↗</a>
    </nav>
  </div>
</header>

<main id="main">

  <section class="hero">
    <div class="wrap hero-inner">
      <div class="hero-copy">
        <p class="eyebrow"><span class="dot"></span>하루 한 편, {DAY}일째</p>
        <h1>매일의 말씀과 찬양을<br>쌓아가는 아카이브</h1>
        <p class="hero-lead">주기도문으로 하루를 열고, 그날의 말씀을 읽고, 그 말씀에서 노래를 만듭니다.
        흩어져 있던 영상과 곡을 한자리에 모아 두었습니다.</p>
        <div class="hero-actions">
          <a class="btn btn-solid" href="#today">오늘의 말씀 보기</a>
          <a class="btn btn-ghost" href="#praise">찬양 {songs_count}곡 둘러보기</a>
        </div>
      </div>
      <dl class="stats">
        <div><dt>말씀 영상</dt><dd>{DAY}<small>일</small></dd></div>
        <div><dt>찬양</dt><dd>{songs_count}<small>곡</small></dd></div>
        <div><dt>발매 예정</dt><dd>{soon_count}<small>곡</small></dd></div>
      </dl>
    </div>
    <div class="hero-rule" aria-hidden="true"></div>
  </section>

  <section class="toolbar-wrap">
    <div class="wrap toolbar">
      <div class="filters" role="group" aria-label="분류 필터">
        <button class="chip is-active" data-cat="all" type="button" aria-pressed="true">전체</button>
        <button class="chip" data-cat="word" type="button">오늘의 말씀</button>
        <button class="chip" data-cat="praise" type="button">찬양 · 가사묵상</button>
        <button class="chip" data-cat="project" type="button">프로젝트</button>
      </div>
      <label class="search">
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg>
        <input id="q" type="search" placeholder="곡명 · 성경 구절로 찾기 (예: 시편, 5:7)" autocomplete="off" aria-label="검색">
      </label>
    </div>
    <div class="wrap bookrow">
      <span class="bookrow-label">성경별</span>
      <div class="filters filters-sm" role="group" aria-label="성경별 필터">
        <button class="chip chip-sm is-active" data-book="all" type="button" aria-pressed="true">전체</button>
        {BOOK_CHIPS}
      </div>
    </div>
  </section>

  <section class="wrap section" id="today" data-section="today">
    <header class="section-head">
      <h2 class="section-title">오늘의 말씀</h2>
      <p class="section-desc">주기도문 → 말씀 → 배경 → 의미 → 적용 → 기도, 여섯 장면으로 이어집니다.</p>
    </header>
    <div class="grid">
    {featured}
    </div>
  </section>

  <section class="wrap section" id="praise" data-section="praise">
    <header class="section-head">
      <h2 class="section-title">찬양과 가사 묵상</h2>
      <p class="section-desc">한 구절에서 시작한 노래들. 가사와 성경 본문을 나란히 두었습니다.
      Suno AI로 만들고 디토 뮤직으로 발매합니다.</p>
    </header>
    <div class="grid song-grid">
    {''.join(cards)}
    </div>
  </section>

  <section class="wrap section" id="past" data-section="past">
    <header class="section-head">
      <h2 class="section-title">지난 말씀</h2>
      <p class="section-desc">최근 편부터 모았습니다. 제목을 누르면 유튜브로 이어집니다.</p>
    </header>
    <div class="past-grid">
    {''.join(past_cards)}
    </div>
  </section>

  <p class="wrap empty" id="empty" hidden>찾는 말씀과 곡이 없습니다. 다른 낱말로 찾아보세요.</p>

</main>

<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <p class="footer-name">TreeBytheStream</p>
      <p class="footer-line">시냇가에 심은 나무가 시절을 좇아 과실을 맺으며<br>그 잎사귀가 마르지 아니함 같으니 <span>시편 1:3</span></p>
    </div>
    <div class="footer-links">
      <a href="https://www.youtube.com/@Sunlit_namu" target="_blank" rel="noopener">유튜브 @Sunlit_namu ↗</a>
      <a href="#top">맨 위로</a>
    </div>
  </div>
  <div class="wrap footer-note">
    <p>성경 본문 출처: 성경전서 개역한글판 (대한성서공회) · 영어 KJV (King James Version) · 주기도문: 개역한글판 마태복음 6:9-13</p>
    <p>© {YEAR} Moo Yeol Kim · TreeBytheStream · 모든 곡과 글은 직접 만들고 기록한 것입니다.</p>
  </div>
</footer>

<script src="assets/app.js" defer></script>
</body>
</html>
"""

open(D("index.html"), "w", encoding="utf-8").write(HTML)
print(f"index.html 생성 완료 · {len(HTML):,} bytes")
