import math
"""
● What is IRT (Item Response Theory)?

  It's the math that makes the test adaptive. After each answer:
  - Correct → increase difficulty (student is strong)
  - Wrong → decrease difficulty (student needs easier questions)

  The formula:

  P(θ) = 1 / (1 + e^(-(θ - b)))     ← probability of correct answer
  θ_new = θ + η * (R - P(θ))         ← update ability score

  Where:
  - θ (theta) = student's current ability
  - b = question difficulty
  - R = 1 if correct, 0 if wrong
  - η (eta) = learning rate (how fast theta changes, e.g. 0.5)

"""
def calculate_probability(theta,difficaulty):
    return 1 / (1 + math.exp(-(theta - difficaulty)))

def update_theta(theta,difficulty,is_correct):
    learning_rate = 0.5
    p = calculate_probability(theta, difficulty)
    new_theta = theta + learning_rate * (is_correct - p)
    return new_theta


