import numpy as np


def exponential_growth(t, V, r):
    # Calculate the rate of tumor growth
    growthrate = r * V

    # Return the calculated growth rate
    return  growthrate


# Define test values
t = 0
V = 200
r = 0.1

# Call the function
result_exp = exponential_growth(t, V, r)



def logistic_growth(t, V, r, K):
    # Calculate the logistic growth rate
    growthrate = r * V * (1 - V / K)

    # Return the calculated growth rate
    return growthrate

# define test values
t = 0
V = 100
r = 0.1
K = 500

# call the function
result_log = logistic_growth(t, V, r, K)



def gompertz_growth(t, V, r, K):
    # Calculate the Gompertz growth rate
    growthrate = r * V * np.log(K/V)

    # Return the calculated growth rate
    return growthrate

# define test values
t = 0
V = 100
r = 0.1
K = 500

result_gomp = gompertz_growth(t, V, r, K)



def von_bertalanffy_growth(t, V, a, b):
    # Calculate the Von Bertalanffy growth rate
    growthrate = a * V ** (2/3) - b * V

    # Return the calculated growth rate
    return growthrate


# Define test values
t = 0
V = 100
a = 0.5
b = 0.05

# Call the function
result_vb = von_bertalanffy_growth(t, V, a, b)


# Print the result
print(result_vb)
