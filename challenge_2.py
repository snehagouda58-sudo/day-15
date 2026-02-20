# Email Spam Detection

P_Spam = 0.30
P_NotSpam = 0.70

P_Offer_given_Spam = 0.80
P_Offer_given_NotSpam = 0.10

# Total probability of Offer
P_Offer = (P_Offer_given_Spam * P_Spam) + (P_Offer_given_NotSpam * P_NotSpam)

# Bayes theorem
P_Spam_given_Offer = (P_Offer_given_Spam * P_Spam) / P_Offer

print("Probability email is spam given offer =", P_Spam_given_Offer)
