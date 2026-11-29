import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
if mode == 'big':
    print(10**6 - (seed - 1))
else:
    # mali n: prvih 22 seedova pokriva sve n = 1..22, ostali su slučajni
    print(seed if seed <= 22 else random.randint(1, 22))
