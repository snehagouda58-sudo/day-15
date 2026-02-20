P_spam = 0.11          
P_ham = 0.89            
P_free_given_spam = 0.40 
P_free_given_ham = 0.05  

P_free = (P_free_given_spam * P_spam) + (P_free_given_ham * P_ham)

P_spam_given_free = (P_free_given_spam * P_spam) / P_free

print("P(Free) =", round(P_free, 3))
print("P(Spam | Free) =", round(P_spam_given_free, 3))

print("Probability email is Spam if it contains 'Free':",
      round(P_spam_given_free * 100, 5), "%")
