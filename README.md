# TreeBytheStream — 말씀·찬양 아카이브

매일의 말씀 영상과 성경 구절에서 시작한 찬양을 한곳에 모은 정적 웹사이트입니다.
`index.html` 하나를 열면 그대로 동작하고, GitHub Pages에 올리면 그 주소가 그대로 아카이브가 됩니다.

**공개 범위** — 유튜브 본편 영상(과 쇼츠)과 TreeBytheStream 찬양곡만 올립니다.
심화 QT 묵상은 공개 사이트에 넣지 않고 개인 메일·드라이브에만 둡니다.
찬송가 한국어 가사를 그대로 쓴 곡(찬송가 106장 등)은 저작권 문제로 공개하지 않습니다.

- 바탕 크림 `#FBF9F4`, 포인트 딥그린 `#1E4D3B`, 골드 `#ECB641`
- 제목 명조(Noto Serif KR), 본문 고딕(Noto Sans KR)
- PC·모바일 반응형, 검색·분류 필터, 접기/펼치기, 클릭 시에만 유튜브 임베드

## ★ 작업 위치와 배포 규칙 (2026-12-15 추가)

- 아카이브는 **`work/treebythestream-archive/` 한 곳에서만** 고칩니다. 다른 경로에 복사본을 만들어 작업하지 마세요.
  (2026-12-14에는 `/workspace/tmp/archive-repo` 사본에서 성탄곡 2곡과 「하늘 아버지」 유튜브 링크를 올렸고,
  12-15에 이 폴더의 오래된 파일로 빌드·강제 푸시하면서 그 작업이 사이트에서 사라졌습니다. 그 사본은 정리했습니다.)
- **수정 전에 항상 원격 최신 상태를 먼저 확인합니다.**
  ```bash
  git fetch origin main
  git log --oneline HEAD..FETCH_HEAD   # 원격에만 있는 커밋 확인
  git pull --ff-only origin main       # 있으면 먼저 받는다
  ```
- `deploy.sh`는 **force push를 쓰지 않습니다.** 원격에 로컬에 없는 커밋이 있거나 히스토리가 갈라져 있으면
  덮어쓰지 않고 경고와 함께 멈춥니다. 그때는 위 명령으로 원격 작업을 먼저 살린 뒤 다시 배포하세요.
- 배포 후에는 브라우저로 `https://kimnamu-bystream.github.io/?v=날짜` (캐시 무시 주소)를 열어
  「오늘의 말씀」 카드와 찬양 카드(특히 「하늘 아버지」의 유튜브 바로 듣기)가 실제로 보이는지 확인합니다.
- `data/qt-*.json`(심화 QT)은 공개 저장소에 올리지 않습니다(`.gitignore` 유지).

## 폴더 구성

```
treebythestream-archive/
├── index.html            ← build.py가 만든 결과물 (이 파일을 열면 사이트가 뜹니다)
├── assets/
│   ├── audio/             카드에서 바로 재생하는 곡 음원 (128kbps MP3)
│   ├── img/               카드·웹툰 그림 (예: webtoon-*.png)
│   ├── style.css         디자인 (색·타이포·레이아웃)
│   └── app.js            분류 필터 · 검색 · 영상 재생
├── data/
│   ├── word-390.json     오늘의 말씀 390일차 대본 (work/scripts/390.json 사본)
│   ├── word-389.json     지난 말씀 389일차 대본 (보관용)
│   ├── songs.json        찬양·프로젝트 카드 목록 (곡명·구절·가사·발매 상태)
│   ├── webtoons.json     묵상 웹툰 목록 (제목·부제·그림 경로·네 컷 대사)
│   └── words.json        유튜브 채널 정보 + 지난 말씀 15편
├── build.py              data/*.json → index.html 생성기
├── deploy.sh             GitHub Pages 배포 (저장소가 준비된 뒤)
└── preview/              검증용 스크린샷
```

## 미리보기

```bash
cd work/treebythestream-archive
python3 -m http.server 8807
# 브라우저에서 http://127.0.0.1:8807/ 열기
```

`index.html`을 파일로 직접 열어도 되지만, 폰트는 인터넷에서 받아 오므로 서버로 여는 편이 정확합니다.

## 내용 갱신

1. 오늘의 말씀을 바꿀 때: `data/word-390.json`을 새 일차 대본(예: `work/scripts/391.json`)으로 교체하고, `build.py`의 `DAY`·`DATE`·`MAIN_ID`·`SHORT_ID`와 본문 구절(`verse`)·소개 문단(`feat-desc`)을 함께 고칩니다. (QT 자료는 이 폴더에 넣지 않습니다.)
   내려온 편은 `data/words.json`의 `recent` 맨 앞에 한 줄로 넣습니다.
2. 곡을 추가할 때: `data/songs.json`의 `items`에 카드를 하나 더 넣습니다.
   `status`는 `released`(배포 완료) / `soon`(발매 예정) / `plan`(준비 중).
   선택 필드 `audio`(예: `assets/audio/haneul-abeoji.mp3`)를 넣으면 카드 안에 재생 버튼이 생기고,
   선택 필드 `youtube`(예: `https://youtu.be/xxxxxxxxxxx`)를 넣으면 카드에서 유튜브를 바로 재생합니다.
   두 필드가 다 있으면 `youtube`가 이기고 하나만 보입니다.
3. 지난 말씀은 `data/words.json`의 `recent`에 한 줄 추가합니다.
4. 웹툰을 추가할 때: 그림을 `assets/img/webtoon-*.png` 로 넣고 `data/webtoons.json`의 `items`에 항목을 하나 더 넣습니다.
   `image`(경로)·`width`·`height`·`alt`(그림 설명)·`subtitle`·`dateLabel`·`panels`(네 컷 대사)를 채웁니다.
   그림은 카드 폭에 맞춰 보이고, 누르면 원본 크기로 새 창에 열립니다.
5. 고친 뒤 `python3 build.py`를 실행하면 `index.html`이 다시 만들어집니다.

## 새 곡이 디토에 접수되면 (매번 이 순서)

1. `data/songs.json`의 `items`에 그 곡 항목을 하나 추가합니다. 넣을 값은 디토 대시보드와 Suno에서 확인한 것만:
   `id`·`title`·`en`·`scripture`·`scriptureText`(개역한글)·`secShort`·`tags`·`status`(`soon`)·
   `statusLabel`(`2026-12-25 발매 예정`)·`statusDetail`(`디토 뮤직 · 릴리즈 1234567 · 주문 #5174499 · Processing`)·
   `length`·`model`·`created`·`mood`·`meditation`·`lyrics`·`suno`. 발매 예정일 순으로 넣습니다.
2. 사이트에서 바로 듣게 하려면 `youtube`를 넣습니다. 디토 발매 뒤 유튜브에 자동으로 생기는 음원 트랙은
   유튜브에서 **곡명 + TreeBytheStream**을 검색하면 채널 `Release - Topic`으로 나옵니다(예: 하늘 아버지 `Jl_Vf9D-E2c`).
   아직 트랙이 없거나 임베드가 막히는 곡은 `youtube`를 비우고, 대신 `audio`에 압축한 MP3(128kbps, 3~5MB)를
   `assets/audio/`에 넣어 카드에서 직접 재생되게 합니다. 둘 중 하나만 씁니다.
3. `python3 build.py` → `./deploy.sh` 순서로 올리고, 공개 주소에서 카드·곡 수(상단 찬양 / 발매 예정)를 확인합니다.

> 새 오디오 파일은 128kbps MP3로 압축해 `assets/audio/`에 넣습니다(원본 WAV는 드라이브에 그대로).
> 저장소는 공개되므로 심화 QT·개인 메일 같은 비공개 자료는 올리지 않습니다.

## 배포 (GitHub Pages)

> 2026-12-13 기준, Pickle의 GitHub 연결(@kimnamu-ByStream)은 **저장소를 새로 만들 권한이 없습니다**
> (`Resource not accessible by integration (createRepository)`). 저장소만 만들어 주시면 바로 올릴 수 있습니다.

**1) 저장소 만들기** — github.com → New repository → 이름 `kimnamu-ByStream.github.io` → **Public** → Create.
**2) Pickle에 저장소 접근 허용** — https://github.com/apps/pickle/installations/new 에서 그 저장소를 선택.
**3) 배포** — `./deploy.sh` (푸시 → Pages 활성화 → 주소 확인까지 자동)
**4) Pages 설정이 필요하면 한 번만** — Settings → Pages → Source: *Deploy from a branch* / `main` / `/ (root)`.
   주소는 `https://kimnamu-bystream.github.io/` 입니다.

권한을 건드리지 않고 올리는 방법도 있습니다. 저장소 화면에서 **Add file → Upload files**로
`index.html`, `assets/`, `data/`를 끌어다 놓고 Commit → Settings → Pages에서 같은 설정을 하면 됩니다.

## 확인한 출처 (2026-12-15 갱신)

- 390일차 본편 `https://youtu.be/9f-L1GwTNsY`, 쇼츠 `https://youtube.com/shorts/Ck9I2lp7t-Q` — YouTube oEmbed로 제목(`주기도문과 말씀 390일차 | 마음이 흔들릴 때, 무엇이 나를 지킬까? · 이사야 26:3`)·채널(`@Sunlit_namu`) 확인
- 「하늘 아버지」 유튜브 영상 `https://youtu.be/Jl_Vf9D-E2c` — 카드 안 임베드 + '유튜브에서 듣기' 링크 (2026-12-14 반영분, 12-15 복구 확인)
- 389일차 본편 `https://youtu.be/-eIHfk64WcM`, 쇼츠 `https://youtube.com/shorts/Xg8zPmQDx_s` — YouTube oEmbed로 제목(`주기도문과 말씀 389일차 | 두려운 밤, 누가 내 손을 잡아 줄까? · 이사야 41:10`)·채널(`@Sunlit_namu`) 확인
- 지난 말씀 375~389일차 15편 — 채널 RSS(`UCbrhdv_Z3i4EehH6fVdjmnQ`)에서 제목·영상 ID·게시일 확인
- 곡 정보·발매 상태·가사 — `documents/`의 릴리즈 메타데이터와 2026-12-10~12 대화 기록에서 확인한 값
- 성경 본문 — 개역한글판, 390일차 본문(이사야 26:3)은 개역한글판 표기 그대로

## 아직 정하지 않은 것

- 곡 카드의 `Suno 제작 기록(비공개)` 링크는 Suno에서 비공개 상태인 곡 페이지입니다. 발매 후에는 스트리밍 링크로 바꾸는 편이 좋습니다.
- `하늘 아버지`, `얘들아, 담대하게`, `나무를 심은 시냇가`는 가사 원문을 확보하지 못해 가사 대신 묵상 글만 넣었습니다.
- 잠언 1~31장은 준비 중 카드로만 두었습니다. 성탄 찬송가 프로젝트는 찬송가 가사 저작권 때문에 공개 사이트에서 뺐습니다.
