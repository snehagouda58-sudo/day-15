# Rain and Traffic

P_Rain = 0.30
P_NoRain = 0.70

P_Traffic_given_Rain = 0.60
P_Traffic_given_NoRain = 0.20

# Total probability of Traffic
P_Traffic = (P_Traffic_given_Rain * P_Rain) + (P_Traffic_given_NoRain * P_NoRain)

# Bayes theorem
P_Rain_given_Traffic = (P_Traffic_given_Rain * P_Rain) / P_Traffic

print("Probability it rained given traffic =", P_Rain_given_Traffic)
