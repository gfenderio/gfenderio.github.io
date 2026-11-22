// ---------------------------------------------------------
// Projects: a deck of cards dealt by the scroll
//
// The projects sit in one pile. While the section holds still under the
// nav, scrolling down deals the top card off to a second pile on the left
// and the next project comes up; scrolling up takes it back. Only the cards
// move. Every position is worked out from the scroll position, so it runs
// both ways and stops wherever the scroll stops.
//
// Falls back to the plain grid with reduced motion, without JS, or on a
// screen too short to hold a card.
// ---------------------------------------------------------
(function () {
    "use strict";

    var deck = document.querySelector(".deck");
    if (!deck) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    var pin = deck.querySelector(".deck-pin");
    var cards = Array.prototype.slice.call(deck.querySelectorAll(".card"));
    var now = deck.querySelector(".deck-now");
    var bar = deck.querySelector(".deck-bar > span");
    var n = cards.length;
    if (n < 2) return;

    // A little life in the pile: each card lies at its own angle.
    var TILT = [2.4, -1.8, 3.1, -2.6, 1.6, -1.2];

    cards.forEach(function (c, i) {
        c.setAttribute("data-no", "No. " + (i < 9 ? "0" : "") + (i + 1));
    });

    // pv chases the scroll position instead of jumping to it, so the cards
    // glide even when the scroll itself comes in steps (wheel notches, touch).
    var geo = null, cur = -1, raf = 0, pv = -1, last = 0;

    function pageTop(el) {
        var top = 0;
        while (el) { top += el.offsetTop; el = el.offsetParent; }
        return top;
    }

    function navH() {
        var nav = document.querySelector(".nav");
        return nav ? nav.offsetHeight : 64;
    }

    function off() {
        deck.classList.remove("is-deck");
        deck.style.height = "";
        cards.forEach(function (c) { c.style.transform = ""; c.style.opacity = ""; c.style.zIndex = ""; });
        geo = null;
    }

    function measure() {
        var vh = window.innerHeight;
        if (vh < 520) { off(); return; }
        deck.classList.add("is-deck");
        var nh = navH();
        var pinH = vh - nh;
        deck.style.setProperty("--pin-h", pinH + "px");
        // Every card the same height: the tallest one sets it.
        cards.forEach(function (c) { c.style.height = ""; });
        var w = cards[0].offsetWidth;
        var h = 0;
        cards.forEach(function (c) { h = Math.max(h, c.offsetHeight); });
        cards.forEach(function (c) { c.style.height = h + "px"; });
        var step = Math.round(vh * 0.5);
        deck.style.height = (pinH + step * (n - 1) + Math.round(vh * 0.25)) + "px";
        var narrow = window.innerWidth <= 760;
        geo = {
            start: pageTop(deck) - nh,
            step: step,
            w: w,
            // Gap from the pile to the dealt pile, and how far the pair sits
            // right of centre so the two piles together are centred.
            far: w * (narrow ? 1.02 : 1.1),
            shift: narrow ? 0 : w * 0.55
        };
        cur = -1;
        kick();
    }

    // Gentle in and out: no sudden burst in the middle of a deal.
    function ease(t) { return 0.5 - Math.cos(Math.PI * t) / 2; }
    function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

    // Waiting in the pile, d cards below the top (d >= 0).
    function inPile(i, d) {
        var k = Math.min(d, 3);
        return {
            x: k * 14, y: k * 12, r: TILT[i % TILT.length] * Math.min(d, 1),
            s: 1 - k * 0.035, o: d > 3 ? Math.max(0, 4 - d) : 1
        };
    }

    // Dealt, e cards below the top of the left pile (e >= 0).
    function dealt(e) {
        var k = Math.min(e, 3);
        return {
            x: -geo.far - k * 10, y: 22 + k * 6, r: -6.5 - k * 1.6,
            s: 0.9, o: 1 - k * 0.2
        };
    }

    function target() {
        var y = window.scrollY || window.pageYOffset;
        return clamp((y - geo.start) / geo.step, 0, n - 1);
    }

    function tick(now) {
        raf = 0;
        if (!geo) return;
        var goal = target();
        var dt = last ? Math.min(0.05, (now - last) / 1000) : 1 / 60;
        last = now;
        if (pv < 0) pv = goal;
        else pv += (goal - pv) * (1 - Math.exp(-dt * 9));
        if (Math.abs(goal - pv) < 0.0005) pv = goal;
        draw(pv);
        if (pv !== goal) raf = requestAnimationFrame(tick);
        else last = 0;
    }

    function kick() {
        if (!raf) raf = requestAnimationFrame(tick);
    }

    function draw(p) {

        for (var i = 0; i < n; i++) {
            var d = i - p, t, z;
            if (d >= 0) {
                t = inPile(i, d);
                z = 50 - i;
            } else if (d > -1) {
                var u = ease(-d), a = inPile(i, 0), b = dealt(0);
                t = {
                    x: a.x + (b.x - a.x) * u,
                    // The card lifts on its way across, then settles.
                    y: a.y + (b.y - a.y) * u - Math.sin(Math.PI * u) * geo.w * 0.07,
                    r: a.r + (b.r - a.r) * u,
                    s: a.s + (b.s - a.s) * u,
                    o: 1
                };
                z = 60 + i;
            } else {
                t = dealt(-d - 1);
                z = 60 + i;
            }
            var c = cards[i];
            c.style.transform = "translate3d(" + (t.x + geo.shift).toFixed(1) + "px," + t.y.toFixed(1) + "px,0) rotate(" + t.r.toFixed(2) + "deg) scale(" + t.s.toFixed(3) + ")";
            c.style.opacity = t.o.toFixed(3);
            c.style.zIndex = z;
        }

        var top = Math.round(p);
        if (top !== cur) {
            cur = top;
            cards.forEach(function (c, i) { c.classList.toggle("is-top", i === top); });
            if (now) now.textContent = (top < 9 ? "0" : "") + (top + 1);
        }
        if (bar) bar.style.transform = "scaleX(" + (p / (n - 1)).toFixed(4) + ")";
    }

    function onScroll() { kick(); }

    // Tabbing into a card that is not on top: scroll to where it is.
    deck.addEventListener("focusin", function (e) {
        if (!geo) return;
        var i = cards.indexOf(e.target.closest(".card"));
        if (i < 0 || i === cur) return;
        var y = geo.start + i * geo.step;
        if (window.__lenis) window.__lenis.scrollTo(y, { immediate: true });
        else window.scrollTo(0, y);
    });

    var rt = 0;
    function remeasure() { clearTimeout(rt); rt = setTimeout(measure, 120); }

    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", remeasure);
    window.addEventListener("load", measure);
    document.addEventListener("langToggled", remeasure);
    // Anything above the deck changing height moves where it starts.
    if (window.ResizeObserver) new ResizeObserver(remeasure).observe(document.body);
    measure();
})();
