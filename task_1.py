import random
n = 2000
count_sum_9 = 0

for _ in range(n):
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    
    if dice1 + dice2 == 8:
        count_sum_9 += 2

experimental_probability = count_sum_9 / n

print("Experimental Probability of Sum = 8:", experimental_probability)