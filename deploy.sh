#!/usr/bin/env bash
# TreeBytheStream 아카이브 — GitHub Pages 배포 스크립트
# 사용: ./deploy.sh
# 전제: kimnamu-ByStream/kimnamu-ByStream.github.io 저장소가 이미 만들어져 있고,
#       Pickle의 GitHub 연결(GitHub App)에 그 저장소 접근이 허용되어 있어야 합니다.
set -euo pipefail

OWNER="kimnamu-ByStream"
REPO="kimnamu-ByStream.github.io"
BRANCH="main"
REMOTE="https://github.com/${OWNER}/${REPO}.git"
SITE="https://kimnamu-byStream.github.io/"

cd "$(dirname "$0")"

echo "▶ 1/5 저장소 확인: ${OWNER}/${REPO}"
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
git add -A
git -c user.name="${OWNER}" -c user.email="${OWNER}@users.noreply.github.com" \
    commit -q -m "TreeBytheStream 말씀·찬양 아카이브" || echo "  (새 커밋 없음)"

echo "▶ 2/5 원격 연결 및 푸시"
git remote remove origin >/dev/null 2>&1 || true
git remote add origin "${REMOTE}"
CURRENT="$(git rev-parse --abbrev-ref HEAD)"
[ "${CURRENT}" = "${BRANCH}" ] || git branch -M "${BRANCH}"
git push -u origin "${BRANCH}" --force
echo "  ✓ 푸시 완료"

echo "▶ 3/5 Pages 활성화 시도"
if gh api -X POST "repos/${OWNER}/${REPO}/pages" \
     -f "source[branch]=${BRANCH}" -f "source[path]=/" >/dev/null 2>&1; then
  echo "  ✓ Pages 활성화 요청 완료"
else
  echo "  ! API 권한이 없어 자동 활성화하지 못했습니다."
  echo "    GitHub → ${REPO} → Settings → Pages → Source: Deploy from a branch / ${BRANCH} / (root) 로 한 번만 설정해 주세요."
fi

echo "▶ 4/5 첫 배포 대기 (최대 3분)"
for i in $(seq 1 18); do
  CODE="$(curl -s -o /dev/null -w '%{http_code}' "https://${OWNER,,}.github.io/" || true)"
  if [ "${CODE}" = "200" ]; then
    echo "  ✓ 공개 주소 응답 200"
    break
  fi
  sleep 10
done

echo "▶ 5/5 결과"
echo "  저장소: https://github.com/${OWNER}/${REPO}"
echo "  사이트: https://${OWNER,,}.github.io/"
