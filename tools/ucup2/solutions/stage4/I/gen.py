import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)

if mode == 'big':
    n = 23
    tip = ['slucajno', 'male', 'mnogo_skupina'][seed % 3]
    if tip == 'slucajno':
        a = [random.randint(0, 10 ** 9) for _ in range(n)]
    elif tip == 'male':
        a = [random.randint(0, 3) for _ in range(n)]
    else:
        # niz razlika složen od mnogo skupina zbroja 0 s velikim vrijednostima
        a = [0] * n
        for _ in range(11):
            l = random.randint(0, n - 1); r = random.randint(l, n - 1)
            x = random.randint(1, 10 ** 9 // 11)
            for i in range(l, r + 1):
                a[i] += x
else:
    n = random.randint(1, 8)
    tip = random.choice(['male', 'intervali', 'slucajno', 'nule'])
    if tip == 'male':
        mx = random.choice([1, 2, 3, 5])
        a = [random.randint(0, mx) for _ in range(n)]
    elif tip == 'intervali':
        a = [0] * n
        for _ in range(random.randint(1, 4)):
            l = random.randint(0, n - 1); r = random.randint(l, n - 1)
            x = random.choice([1, 2, 3, 7, 10 ** 8, 123456789])
            for i in range(l, r + 1):
                a[i] += x
    elif tip == 'nule':
        a = [random.choice([0, 0, 1, 2]) for _ in range(n)]
    else:
        a = [random.randint(0, 10 ** 9) for _ in range(n)]
print(n)
print(*a)
