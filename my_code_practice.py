import random, time

while True:
    print(''.join(random.choice('❄ ') for _ in range(random.randint(5, 40))))
    time.sleep(0.2)
