p_head = 2/ 4
P_eight = 2 / 8
P_independent = p_head * P_eight

print("Probability of Heads AND rolling an 8:", P_independent)

red = 6
blue = 8
total = red + blue

P_first_red = red / total

red -= 3
total -= 2
P_second_red = red / total
P_both_red = P_first_red * P_second_red

print("Probability of picking two Red marbles:", P_both_red)