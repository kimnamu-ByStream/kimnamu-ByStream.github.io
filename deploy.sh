#!/usr/bin/env bash
# TreeBytheStream 아카이브 — GitHub Pages 배포 스크립트
# 사용: ./deploy.sh
# 전제: kimnamu-ByStream/kimnamu-ByStream.github.io 저장소가 이미 만들어져 있고,
#       Pickle의 GitHub 연결(GitHub App)에 그 저장소 접근이 허용되어 있어야 합니다.
#
# ★ 안전 규칙 (2026-12-15 추가)
#   - 배포 전에 반드시 원격(origin main)을 fetch 해서 로컬과 비교합니다.
#   - 원격에 로컬에 없는 커밋이 있거나 히스토리가 갈라져 있으면 절대 덮어쓰지 않고 중단합니다.
#   - git push --force 는 쓰지 않습니다. (한 번의 강제 푸시가 다른 곳에서 올린 작업을 지운 적이 있습니다)
set -euo pipefail

OWNER="kimnamu-ByStream"
REPO="kimnamu-ByStream.github.io"
BRANCH="main"
REMOTE="https://github.com/${OWNER}/${REPO}.git"
SITE="https://kimnamu-bystream.github.io/"

cd "$(dirname "$0")"

echo "▶ 1/6 저장소 확인: ${OWNER}/${REPO}"
if ! gh repo view "${OWNER}/${REPO}" --json name >/dev/null 2>&1; then
  echo "  ✗ 저장소를 볼 수 없습니다."
  echo "    · 저장소가 아직 없다면 GitHub에서 새 저장소 ${REPO} 를 Public으로 만드세요."
  echo "    · 이미 있다면 https://github.com/apps/pickle/installations/new 에서 그 저장소 접근을 허용하세요."
  exit 1
fi
echo "  ✓ 확인됨"

if [ ! -d .git ]; then
  git init -q
  git checkout -q -b "${BRANCH}"
fi

echo "▶ 2/6 원격 최신 상태 확인 (git fetch)"
git remote remove origin >/dev/null 2>&1 || true
git remote add origin "${REMOTE}"
if git fetch -q origin "${BRANCH}" 2>/dev/null; then
  REMOTE_HEAD="$(git rev-parse FETCH_HEAD)"
  LOCAL_HEAD="$(git rev-parse HEAD 2>/dev/null || echo none)"
  echo "  원격 ${BRANCH}: ${REMOTE_HEAD:0:7} / 로컬: ${LOCAL_HEAD:0:7}"
  if [ "${LOCAL_HEAD}" = "none" ]; then
    echo "  · 로컬에 커밋이 없습니다. 원격 이력을 그대로 이어받습니다."
    git reset -q --mixed "${REMOTE_HEAD}"
  elif [ "${REMOTE_HEAD}" != "${LOCAL_HEAD}" ]; then
    if git merge-base --is-ancestor "${REMOTE_HEAD}" "${LOCAL_HEAD}"; then
      echo "  ✓ 로컬이 원격보다 앞서 있습니다 (정상 배포 가능)"
    elif git merge-base --is-ancestor "${LOCAL_HEAD}" "${REMOTE_HEAD}"; then
      echo "  ✗ 원격에 로컬에 없는 커밋이 있습니다. 덮어쓰지 않고 중단합니다."
      echo "    먼저 실행하세요: git pull --ff-only origin ${BRANCH}"
      exit 1
    else
      echo "  ✗ 로컬과 원격 히스토리가 갈라져 있습니다. 덮어쓰지 않고 중단합니다."
      echo "    · 원격에 다른 곳에서 올린 작업이 있는지 먼저 확인하세요:"
      echo "      git log --oneline HEAD..FETCH_HEAD"
      echo "    · 그 작업을 살려야 한다면 병합한 뒤 다시 배포하세요."
      exit 1
    fi
  else
    echo "  ✓ 원격과 같은 상태"
  fi
else
  echo "  · 원격 ${BRANCH} 브랜치를 아직 읽을 수 없습니다(첫 배포로 간주)."
fi

echo "▶ 3/6 커밋"
git add -A
git -c user.name="${OWNER}" -c user.email="${OWNER}@users.noreply.github.com" \
    commit -q -m "TreeBytheStream 말씀·찬양 아카이브" || echo "  (새 커밋 없음)"

CURRENT="$(git rev-parse --abbrev-ref HEAD)"
[ "${CURRENT}" = "${BRANCH}" ] || git branch -M "${BRANCH}"

echo "▶ 4/6 푸시 (force 없음)"
git push -u origin "${BRANCH}"
echo "  ✓ 푸시 완료"

echo "▶ 5/6 Pages 활성화 시도"
if gh api -X POST "repos/${OWNER}/${REPO}/pages" \
     -f "source[branch]=${BRANCH}" -f "source[path]=/" >/dev/null 2>&1; then
  echo "  ✓ Pages 활성화 요청 완료"
else
  echo "  ! API 권한이 없어 자동 활성화하지 못했습니다."
  echo "    GitHub → ${REPO} → Settings → Pages → Source: Deploy from a branch / ${BRANCH} / (root) 로 한 번만 설정해 주세요."
fi

echo "▶ 6/6 공개 주소 확인 (캐시 무시)"
for i in $(seq 1 18); do
  CODE="$(curl -s -o /dev/null -w '%{http_code}' "https://${OWNER,,}.github.io/?v=$(date +%s)" || true)"
  if [ "${CODE}" = "200" ]; then
    echo "  ✓ 공개 주소 응답 200"
    break
  fi
  sleep 10
done

echo "  저장소: https://github.com/${OWNER}/${REPO}"
echo "  사이트: ${SITE}"
echo "  ※ 배포 후 반드시 브라우저로 실제 페이지를 새로 열어(캐시 무시) 확인하세요."
