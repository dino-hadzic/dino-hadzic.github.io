#!/usr/bin/env python3
"""Lokalni interaktor (sudac) za oba pokretanja.

    python3 interactor.py <naredba rješenja...> < ulaz_prvog_pokretanja

Pokrene rješenje u načinu "prepare", provjeri format savjeta, zatim ga pokrene u načinu "play"
i preko cijevi igra sve partije točno po protokolu iz teksta zadatka (odgovori ".", "-", "+", "!",
"##" za nevaljan potez ili prekoračenje 1350 promašaja). Ispisuje broj promašaja po testu.
Funkciju judge() koristi i run_interactive.py.
"""
import subprocess
import sys

MAX_MISSES = 1350


def judge(cmd, decks):
    """Vrati popis promašaja po partiji; baca RuntimeError ako rješenje pogriješi."""
    t = len(decks)
    r = subprocess.run(cmd, input='prepare\n%d\n%s\n' % (t, '\n'.join(decks)),
                       capture_output=True, text=True, timeout=20)
    if r.returncode != 0:
        raise RuntimeError('prepare: izlazni kod %d' % r.returncode)
    hints = r.stdout.split()
    if len(hints) != t or any(len(h) != 50 or set(h) - set('01') for h in hints):
        raise RuntimeError('prepare: krivi format savjeta')

    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def send(s):
        p.stdin.write(s + '\n')
        p.stdin.flush()

    def fail(msg):
        try:
            send('##')
        except OSError:
            pass
        p.kill()
        raise RuntimeError('play: ' + msg)

    send('play')
    send(str(t))
    total = 0
    result = []
    for deck, hint in zip(decks, hints):
        send(hint)
        up = [False] * 50
        closed = 50
        misses = 0
        first = None
        while closed:
            line = p.stdout.readline().strip()
            if not line.isdigit() or not 1 <= int(line) <= 50:
                fail('nevaljana pozicija %r' % line)
            q = int(line) - 1
            if up[q] or q == first:
                fail('karta %d je već otvorena' % (q + 1))
            if first is None:
                first = q
                send(deck[q] + '.')
            elif deck[q] == deck[first]:
                up[q] = up[first] = True
                closed -= 2
                first = None
                send(deck[q] + ('+' if closed else '!'))
            else:
                if total + misses + 1 > MAX_MISSES:
                    fail('više od %d promašaja' % MAX_MISSES)
                misses += 1
                first = None
                send(deck[q] + '-')
        total += misses
        result.append(misses)
    p.stdin.close()
    extra = p.stdout.read().strip()
    if p.wait(timeout=10) != 0 or extra:
        raise RuntimeError('play: višak izlaza ili izlazni kod različit od 0')
    return result


if __name__ == '__main__':
    data = sys.stdin.read().split()
    assert data[0] == 'prepare'
    res = judge(sys.argv[1:], data[2:2 + int(data[1])])
    print('promašaji po testu:', *res)
    print('ukupno:', sum(res), '(dopušteno %d)' % MAX_MISSES)
