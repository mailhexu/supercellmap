from supercell import SupercellBuilder
import numpy as np


def test_phase_factor():
    scbuilder = SupercellBuilder(sc_matrix=[2, 2, 2])
    factor = scbuilder.apply_kpoint_phase(qpoint=(0, 0, 0.5), phase=0)
    assert ((factor == np.array([1., -1., 1., -1., 1., -1., 1., -1.])).all())
    xsc = scbuilder.apply_kpoint_phase(x=[1, 2, 3], qpoint=[0, 0, 0.5])
    xsc_ref = [
        1.,
        2.,
        3.,
        -1.,
        -2.,
        -3.,
        1.,
        2.,
        3.,
        -1.,
        -2.,
        -3.,
        1.,
        2.,
        3.,
        -1.,
        -2.,
        -3.,
        1.,
        2.,
        3.,
        -1.,
        -2.,
        -3.,
    ]

    assert ((xsc == xsc_ref).all())

    Rvecs = scbuilder.Rvector_for_each_element(n_ind=2)
    print(Rvecs)


def test():
    test_phase_factor()


# test()
