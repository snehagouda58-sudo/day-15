# Student Performance

P_Regular = 0.40
P_Irregular = 0.60

P_Pass_given_Regular = 0.90
P_Pass_given_Irregular = 0.50

# Total probability of pass
P_Pass = (P_Pass_given_Regular * P_Regular) + (P_Pass_given_Irregular * P_Irregular)

# Bayes theorem
P_Regular_given_Pass = (P_Pass_given_Regular * P_Regular) / P_Pass

print("Probability student was regular given pass =", P_Regular_given_Pass)
