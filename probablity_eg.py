total_people = 100
smokers = 40
cancer = 10
smokers_with_cancer = 8



# Calculate P(Cancer / Smoker)
P_cancer_given_smoker = smokers_with_cancer / smokers

#calculate P(smoker / cancer)
P_smoker_given_cancer = smokers_with_cancer / cancer

print("P(Cancer | Smoker) =", P_cancer_given_smoker)
print("Probability of smoker given cancer:", P_smoker_given_cancer)