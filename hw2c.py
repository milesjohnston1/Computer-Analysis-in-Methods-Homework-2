# region imports
from copy import deepcopy
from NumericalMethods import GaussSeidel
from Gauss_Elim import AugmentMatrix

from copy import deepcopy
from NumericalMethods import GaussSeidel
from Gauss_Elim import AugmentMatrix

# endregion
def main():
    A1 = [
        [3.0, -1.0, 1.0],
        [1.0,  4.0, 1.0],
        [2.0,  1.0, 2.0]
    ]
    b1 = [2.0, 12.0, 10.0]
    Aaug1 = AugmentMatrix(A1, b1)
    x1 = [0.0, 0.0, 0.0]
    sol1 = GaussSeidel(deepcopy(Aaug1), x1, Niter=15)

    print("System 1 solution (x1,x2,x3):")
    print(["{:.6f}".format(v) for v in sol1])

    A2 = [
        [1.0, 10.0, 2.0,  4.0],
        [3.0,  1.0, 4.0, 12.0],
        [9.0,  2.0, 3.0,  4.0],
        [1.0,  2.0, 7.0,  3.0]
    ]
    b2 = [2.0, 12.0, 21.0, 37.0]
    Aaug2 = AugmentMatrix(A2, b2)
    x2 = [0.0, 0.0, 0.0, 0.0]
    sol2 = GaussSeidel(deepcopy(Aaug2), x2, Niter=15)

    print("\nSystem 2 solution (x1,x2,x3,x4):")
    print(["{:.6f}".format(v) for v in sol2])


if __name__=="__main__":
    main()