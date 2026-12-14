/* TreeBytheStream 아카이브 — 필터 · 검색 · 영상 재생 */
(function () {
  "use strict";

  var state = { cat: "all", book: "all", q: "" };

  var items = Array.prototype.slice.call(
    document.querySelectorAll("main [data-cat]:not(.chip)")
  );
  var sections = Array.prototype.slice.call(
    document.querySelectorAll("[data-section]")
  );
  var emptyMsg = document.getElementById("empty");
  var input = document.getElementById("q");

  function norm(s) {
    return (s || "").toLowerCase().replace(/\s+/g, "");
  }

  function matches(el) {
    if (state.cat !== "all" && el.getAttribute("data-cat") !== state.cat) return false;

    if (state.book !== "all") {
      var books = el.getAttribute("data-books") || "";
      if (books.indexOf(state.book) === -1) return false;
    }

    if (state.q) {
      var hay = norm(el.textContent);
      if (hay.indexOf(norm(state.q)) === -1) return false;
    }
    return true;
  }

  function apply() {
    var total = 0;
    items.forEach(function (el) {
      var ok = matches(el);
      el.hidden = !ok;
      if (ok) total++;
    });

    sections.forEach(function (sec) {
      var visible = sec.querySelectorAll("[data-cat]:not([hidden])").length;
      sec.hidden = visible === 0;
    });

    if (emptyMsg) emptyMsg.hidden = total !== 0;
  }

  // 분류 칩
  var catChips = document.querySelectorAll(".chip[data-cat]");
  Array.prototype.forEach.call(catChips, function (chip) {
    chip.addEventListener("click", function () {
      Array.prototype.forEach.call(catChips, function (c) {
        c.classList.remove("is-active");
        c.setAttribute("aria-pressed", "false");
      });
      chip.classList.add("is-active");
      chip.setAttribute("aria-pressed", "true");
      state.cat = chip.getAttribute("data-cat");
      apply();
    });
  });

  // 성경별 칩
  var bookChips = document.querySelectorAll(".chip[data-book]");
  Array.prototype.forEach.call(bookChips, function (chip) {
    chip.addEventListener("click", function () {
      Array.prototype.forEach.call(bookChips, function (c) {
        c.classList.remove("is-active");
        c.setAttribute("aria-pressed", "false");
      });
      chip.classList.add("is-active");
      chip.setAttribute("aria-pressed", "true");
      state.book = chip.getAttribute("data-book");
      apply();
    });
  });

  // 검색
  if (input) {
    var t;
    input.addEventListener("input", function () {
      clearTimeout(t);
      t = setTimeout(function () {
        state.q = input.value.trim();
        apply();
      }, 120);
    });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        input.value = "";
        state.q = "";
        apply();
      }
    });
  }

  // 유튜브: 클릭할 때만 임베드 (첫 화면 가볍게)
  Array.prototype.forEach.call(document.querySelectorAll(".video[data-yt]"), function (box) {
    function load() {
      var id = box.getAttribute("data-yt");
      var label = box.getAttribute("data-title") || "영상";
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + id +
        "?autoplay=1&rel=0&modestbranding=1&playsinline=1";
      f.title = label;
      f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
      f.allowFullscreen = true;
      f.loading = "lazy";
      box.innerHTML = "";
      box.appendChild(f);
      box.classList.add("is-playing");
    }
    box.addEventListener("click", load);
    box.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        load();
      }
    });
    box.setAttribute("tabindex", "0");
    box.setAttribute("role", "button");
  });

  // 카드 안 오디오: 재생/정지 · 진행 바 · 시간 (한 번에 한 곡만)
  var players = Array.prototype.slice.call(document.querySelectorAll("[data-audio]"));

  function fmtTime(t) {
    if (!isFinite(t) || t < 0) return "0:00";
    var m = Math.floor(t / 60);
    var s = Math.floor(t % 60);
    return m + ":" + (s < 10 ? "0" : "") + s;
  }

  players.forEach(function (wrap) {
    var audio = wrap.querySelector("audio");
    var btn = wrap.querySelector("[data-play]");
    var seek = wrap.querySelector(".audio-seek");
    var cur = wrap.querySelector("[data-cur]");
    var dur = wrap.querySelector("[data-dur]");
    if (!audio || !btn) return;

    btn.addEventListener("click", function () {
      if (audio.paused) {
        players.forEach(function (other) {
          var o = other.querySelector("audio");
          if (o && o !== audio) o.pause();
        });
        var p = audio.play();
        if (p && p.catch) p.catch(function () {});
      } else {
        audio.pause();
      }
    });

    audio.addEventListener("play", function () {
      wrap.classList.add("is-playing");
      btn.setAttribute("aria-pressed", "true");
      btn.setAttribute("aria-label", btn.getAttribute("aria-label").replace(/재생$/, "일시정지"));
    });
    audio.addEventListener("pause", function () {
      wrap.classList.remove("is-playing");
      btn.setAttribute("aria-pressed", "false");
      btn.setAttribute("aria-label", btn.getAttribute("aria-label").replace(/일시정지$/, "재생"));
    });
    audio.addEventListener("loadedmetadata", function () {
      if (dur && isFinite(audio.duration)) dur.textContent = fmtTime(audio.duration);
    });
    audio.addEventListener("timeupdate", function () {
      if (cur) cur.textContent = fmtTime(audio.currentTime);
      if (seek && audio.duration) seek.value = (audio.currentTime / audio.duration) * 100;
    });
    audio.addEventListener("ended", function () {
      audio.currentTime = 0;
      if (seek) seek.value = 0;
      if (cur) cur.textContent = "0:00";
    });
    if (seek) {
      seek.addEventListener("input", function () {
        if (audio.duration) audio.currentTime = (seek.value / 100) * audio.duration;
      });
    }
  });

  apply();
})();
