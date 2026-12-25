// Logic tests for all six offline views. No browser or rendering dependencies.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function page(name, initial = {}) {
    const filename = 'L12_' + name + '.html';
    const html = fs.readFileSync(path.join(__dirname, filename), 'utf8');
    const [markup, js] = html.split('<script>');
    const elements = Object.create(null);
    function register(source) {
        for (const match of source.matchAll(/<([a-z0-9]+)\b[^>]* id="([^"]+)"[^>]*>/gi)) {
            const [, tag, id] = match;
            assert(!elements[id], 'Repeated id ' + id);
            const element = {
                id, tag, checked: false, classList: {toggle() {}},
                setAttribute(key, value) { this[key] = value; },
                addEventListener(event, fn) { this['on' + event] = fn; },
                append(child) { register(child.innerHTML); },
            };
            for (const [, key, value] of match[0].matchAll(/ (min|max|value)="([^"]+)"/g))
                element[key] = value;
            if (id in initial) element.value = initial[id];
            elements[id] = element;
        }
    }
    register(markup);
    const document = {
        getElementById(id) {
            assert(elements[id], filename + ' missing ' + id);
            return elements[id];
        },
        querySelectorAll(tag) { return Object.values(elements).filter(e => e.tag === tag); },
        createElement() { return {}; },
    };
    const context = vm.createContext({document, assert});
    const run = src => vm.runInContext(src, context, {filename});
    run(js.split('</script>')[0]);
    function check(...ids) {
        for (const id of ids) {
            const svg = elements[id].innerHTML;
            assert(svg && !/NaN|Infinity|undefined/.test(svg), filename + ' invalid plot ' + id);
        }
    }
    return {ui: elements, check, run};
}

{
    const {ui, check} = page('spiral');
    for (const key of ['same', 'tails', 'limits', 'cover']) {
        ui[key].onclick();
        check('plot0', 'plot1');
        for (const id of ['plot0', 'plot1']) {
            assert.equal(ui[id].innerHTML.match(/<circle /g).length, 4);
        }
        if (key === 'same') {
            assert.equal(ui.g0.textContent, ui.g1.textContent);
            assert.notEqual(ui.l0.textContent, ui.l1.textContent);
        }
    }
}
for (const name of ['explorer', 'contacts']) {
    const {ui, check} = page(name);
    for (const mode of name === 'explorer' ? ['lo', 'hi', 'bar'] : ['pin', 'lo', 'hi', 'bar']) {
        ui[mode].onclick();
        const input = ui.slider;
        for (let j = 0; j <= 20; ++j) {
            input.value = +input.min + (input.max - input.min) * j / 20;
            const result = input.oninput();
            check('geom');
            if (name === 'explorer') {
                assert.equal(result.valid, mode !== 'bar');
                assert.equal(result.sign, {lo: -1, hi: 1, bar: 0}[mode]);
            } else {
                const contact = mode === 'pin' && j === 10;
                assert.equal(result.eligible, mode === 'bar' ? 'Blocked' : contact ? 'Weak only' : 'Strict');
            }
        }
    }
}
{
    const {ui, check} = page('match');
    for (const direction of [1, -1]) {
        for (const bend of [0, 25, 100]) {
            ui.bend.value = bend;
            for (const t of [0, 250, 500, 750, 1000]) {
                ui.t.value = t;
                const {at, a} = ui.t.oninput();
                const [u, v] = at.uv, [x, y] = at.xy;
                assert(Math.abs(x - u - v) < 1e-9 && Math.abs(y - u*u + v*v/4) < 1e-9);
                if (t === 0 || t === 1000) assert(x === 3 && y === 0);
                if (t === 500) assert(x === 0 && y === 0);
                assert(bend ? Math.sign(a) === direction : a === 0);
                check('pre', 'post');
            }
        }
        ui.rev.onclick();
    }
}
{
    const {ui, check} = page('joint', {count: '2'});
    for (let n = 0; n <= 2; ++n) {
        ui.count.value = n;
        ui.count.onchange();
        const count = [0, 4, 12][n];
        const contacts = new Set();
        for (let j = 0; j < count; ++j) {
            ui.next.onclick();
            assert(ui.result.textContent.includes('touches'));
            contacts.add(ui.s.value);
            check('a', 'b');
        }
        assert.equal(contacts.size, count);
        ui.end.onclick();
        assert(ui.result.textContent.includes('Second reading differs'));
    }
    ui.spiral.onclick();
    ui.next.onclick();
    assert(ui.result.textContent.includes('still misses'));
    check('a', 'b');
}
{
    const {ui, check, run} = page('bit');
    check('left', 'right');
    ui.other.onclick();
    for (const j of [-400, 0, 400]) {
        ui.gap.value = j;
        ui.gap.oninput();
        check('left', 'right');
    }
    ui.first.onclick();
    ui.reset.onclick();
    assert.equal(+ui.gap.value, 0);
    assert(ui.result.textContent.includes('different chords'));
    // Reuse the actual sample function. The interval proof is in L12_bit.py.
    run(`
        for (let j = -400; j <= 400; ++j) {
            const gap = g0 + j / 10000;
            for (const observer of [star, z]) {
                const lo = sample(gap, false, observer), hi = sample(gap, true, observer);
                assert(Math.abs(gap - abs(lo.p)*A*nu/(abs(c)*L)) < 1e-12);
                assert(Math.abs(gap - (1-abs(hi.p)*B*nu/L)) < 1e-12);
                assert(Number.isFinite(lo.angle + hi.angle));
                if (observer === star) assert(lo.wind === 0 && hi.wind === 1);
                if (observer === z && j === 0) {
                    assert(abs(sub(lo.w, hi.w)) < 1e-12 && lo.bit === hi.bit);
                    assert(Math.abs(lo.angle - hi.angle) < 1e-10);
                    assert(Math.abs(lo.side - hi.side) < 1e-12);
                    assert(abs(sub(lo.q, hi.q)) > lo.side);
                }
            }
        }
    `);
}
console.log('Six views checked, including 801 gap settings at each of two observers.');
