#region imports
from math import sqrt, pi, exp
from NumericalMethods import GPDF, Simpson, Probability
#endregion
from NumericalMethods import GPDF, Probability
#region function definitions
def main():
    """
    I want to integrate the Gaussian probability density function between
    a left hand limit = (mean - 5*stDev) to a right hand limit = (c).  Here
    is my step-by-step plan:
    1. Decide mean, stDev, and c and if I want P(x>c) or P(x<c).
    2. Define args tuple and c to be passed to Probability
    3. Pass args, and a callback function (GPDF) to Probability
    4. In probability, pass along GPDF to Simpson along with the appropriate args tuple
    5. Return the required probability from Probability and print to screen.
    :return: Nothing to return, just print results to screen.
    """
    #region testing user input
    # The following code solicites user input through the CLI.
    mu1 = 100.0
    sig1 = 12.5
    c1 = 105.0
    p1 = Probability(GPDF, (mu1, sig1), c1, GT=False)

    mu2 = 100.0
    sig2 = 3.0
    c2 = mu2 + 2.0 * sig2
    p2 = Probability(GPDF, (mu2, sig2), c2, GT=True)

    print("P(x<{:0.2}|N({:0.0f},{:0.1f}))={:0.2f}".format(c1, mu1, sig1, p1))
    print("P(x>{:0.2}|N({:0.0f},{:0.0f}))={:0.2f}".format(c2, mu2, sig2, p2))
    #endregion
#endregion

if __name__ == "__main__":
    main()