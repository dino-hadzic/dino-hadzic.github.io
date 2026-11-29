import random, sys
seed = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else 'small'
random.seed(seed)
# Ulaz je jedna godina; svih mogućih ulaza je samo 68.
if mode == 'big':
    print([2037, 1970, 2036][seed % 3])        # rubovi raspona i zadnja prijestupna godina
elif seed <= 68:
    print(1969 + seed)                         # prvih 68 testova pokrije SVE dopuštene godine
else:
    print(random.randint(1970, 2037))
