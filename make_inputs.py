#!/usr/bin/env python3
"""Write all inputs of the test set into inputs/: 13 systems x 4 mixing settings, one reference input for every
system and one GAPW input; then the second set of 8 systems.

The systems of the first set were fixed before the first run. The second set was written after the new default values
of MAX_STEP and R_FACTOR had been chosen, and no value was changed after its runs. The reference energy of a system
is BROYDEN_MIXING with EPS_SCF 1.0E-9.
"""
import math
import os
import random


def rotation(rng):
    """Rotation matrix of a random unit quaternion."""
    q = [rng.gauss(0, 1) for _ in range(4)]
    n = math.sqrt(sum(x * x for x in q))
    w, x, y, z = [c / n for c in q]
    return [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]


def water_box():
    """8 water molecules on a 2 x 2 x 2 mesh of 3.1 Angstrom with random orientations (fixed seed)."""
    rng = random.Random(1)
    lines = []
    for i in range(8):
        origin = [3.1 * ((i >> k) & 1) + 0.7 for k in range(3)]
        rot = rotation(rng)
        for element, r in (("O", (0, 0, 0)), ("H", (0.757, 0.586, 0)), ("H", (-0.757, 0.586, 0))):
            pos = [origin[a] + sum(rot[a][b] * r[b] for b in range(3)) for a in range(3)]
            lines.append(f"{element} " + " ".join(f"{p:.4f}" for p in pos))
    return "\n".join(lines)


FCC = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]


def fcc(element, shift=(0, 0, 0)):
    return "\n".join(f"{element} " + " ".join(f"{a + b:.3f}" for a, b in zip(r, shift)) for r in FCC)


H2O = "O 0.000 0.000 0.117\nH 0.000 0.757 -0.469\nH 0.000 -0.757 -0.469"
SR = "DZVP-MOLOPT-SR-GTH"
O_H = [("O", SR, "GTH-PBE-q6", ""), ("H", SR, "GTH-PBE-q1", "")]
SMEAR_1000K = ("      &SMEAR ON\n        METHOD FERMI_DIRAC\n"
               "        ELECTRONIC_TEMPERATURE [K] 1000\n      &END SMEAR\n")
SMEAR_FREE_MOMENT = SMEAR_1000K.replace("      &END SMEAR", "        FIXED_MAGNETIC_MOMENT -1.0\n      &END SMEAR")

SYSTEMS = {
    # molecules, Gamma point
    "h2o": dict(cell="ABC 8.0 8.0 8.0", coord=H2O, kinds=O_H),
    "n2": dict(cell="ABC 8.0 8.0 8.0", coord="N 0.37 0.21 0.13\nN 0.37 0.21 1.23",
               kinds=[("N", SR, "GTH-PBE-q5", "")]),
    "water_box_8": dict(cell="ABC 6.2 6.2 6.2", coord=water_box(), kinds=O_H),
    # insulators, k-points
    "si8": dict(cell="ABC 5.431 5.431 5.431", coord=fcc("Si") + "\n" + fcc("Si", (.25, .25, .25)), scaled=True,
                kinds=[("Si", SR, "GTH-PBE-q4", "")], kp="2 2 2"),
    "si8_gamma": dict(cell="ABC 5.431 5.431 5.431", coord=fcc("Si") + "\n" + fcc("Si", (.25, .25, .25)),
                      scaled=True, kinds=[("Si", SR, "GTH-PBE-q4", "")]),
    "mgo8": dict(cell="ABC 4.212 4.212 4.212", coord=fcc("Mg") + "\n" + fcc("O", (.5, .5, .5)), scaled=True,
                 kinds=[("Mg", SR, "GTH-PBE-q10", ""), ("O", SR, "GTH-PBE-q6", "")], kp="2 2 2", cutoff=500),
    # metals and graphene, k-points and Fermi-Dirac occupation
    "al4": dict(cell="ABC 4.05 4.05 4.05", coord=fcc("Al"), scaled=True,
                kinds=[("Al", SR, "GTH-PBE-q3", "")], kp="4 4 4", smear=SMEAR_1000K, added=10),
    "cu4": dict(cell="ABC 3.615 3.615 3.615", coord=fcc("Cu"), scaled=True,
                kinds=[("Cu", SR, "GTH-PBE-q11", "")], kp="4 4 4", smear=SMEAR_1000K, added=10, cutoff=500),
    "graphene": dict(cell="ABC 2.467 2.467 12.0\n      ALPHA_BETA_GAMMA 90 90 120",
                     coord="C 0.0 0.0 0.5\nC 0.333333333 0.666666667 0.5", scaled=True,
                     kinds=[("C", SR, "GTH-PBE-q4", "")], kp="6 6 1", smear=SMEAR_1000K, added=4, cutoff=400),
    # two spin channels
    "o2_triplet": dict(cell="ABC 8.0 8.0 8.0", coord="O 0.0 0.0 0.0\nO 0.0 0.0 1.21",
                       kinds=[O_H[0]], uks=3),
    "h2o_uks_singlet": dict(cell="ABC 8.0 8.0 8.0", coord=H2O, kinds=O_H, uks=1),
    "fe2_bcc": dict(cell="ABC 2.87 2.87 2.87", coord="Fe 0.0 0.0 0.0\nFe 0.5 0.5 0.5", scaled=True,
                    kinds=[("Fe", SR, "GTH-PBE-q16", "      MAGNETIZATION 2.5\n")], kp="4 4 4",
                    smear=SMEAR_FREE_MOMENT, added=10, uks=5, cutoff=600),
    "al4_uks": dict(cell="ABC 4.05 4.05 4.05", coord=fcc("Al"), scaled=True,
                    kinds=[("Al", SR, "GTH-PBE-q3", "")], kp="2 2 2", smear=SMEAR_FREE_MOMENT, added=10, uks=1),
}

SECOND_SET = {
    "nh3": dict(cell="ABC 8.0 8.0 8.0", coord="N 0.0 0.0 0.116\nH 0.0 0.940 -0.271\nH 0.814 -0.470 -0.271\n"
                "H -0.814 -0.470 -0.271", kinds=[("N", SR, "GTH-PBE-q5", ""), O_H[1]]),
    "co": dict(cell="ABC 8.0 8.0 8.0", coord="C 0.0 0.0 0.0\nO 0.0 0.0 1.14",
               kinds=[("C", SR, "GTH-PBE-q4", ""), O_H[0]]),
    "no_doublet": dict(cell="ABC 8.0 8.0 8.0", coord="N 0.0 0.0 0.0\nO 0.0 0.0 1.16",
                       kinds=[("N", SR, "GTH-PBE-q5", ""), O_H[0]], uks=2),
    "diamond8": dict(cell="ABC 3.567 3.567 3.567", coord=fcc("C") + "\n" + fcc("C", (.25, .25, .25)), scaled=True,
                     kinds=[("C", SR, "GTH-PBE-q4", "")], kp="2 2 2", cutoff=400),
    "nacl8": dict(cell="ABC 5.64 5.64 5.64", coord=fcc("Na") + "\n" + fcc("Cl", (.5, .5, .5)), scaled=True,
                  kinds=[("Na", SR, "GTH-PBE-q9", ""), ("Cl", SR, "GTH-PBE-q7", "")], kp="2 2 2", cutoff=400),
    "gaas8": dict(cell="ABC 5.653 5.653 5.653", coord=fcc("Ga") + "\n" + fcc("As", (.25, .25, .25)), scaled=True,
                  kinds=[("Ga", SR, "GTH-PBE-q13", ""), ("As", SR, "GTH-PBE-q5", "")], kp="2 2 2", cutoff=500),
    "mg2_hcp": dict(cell="ABC 3.21 3.21 5.21\n      ALPHA_BETA_GAMMA 90 90 120",
                    coord="Mg 0.333333333 0.666666667 0.25\nMg 0.666666667 0.333333333 0.75", scaled=True,
                    kinds=[("Mg", SR, "GTH-PBE-q10", "")], kp="6 6 4", smear=SMEAR_1000K, added=10, cutoff=400),
    "ni4": dict(cell="ABC 3.52 3.52 3.52", coord=fcc("Ni"), scaled=True,
                kinds=[("Ni", SR, "GTH-PBE-q18", "      MAGNETIZATION 0.6\n")], kp="4 4 4",
                smear=SMEAR_FREE_MOMENT, added=10, uks=3, cutoff=600),
}

BROYDEN = "METHOD BROYDEN_MIXING\n        ALPHA 0.4\n        NBUFFER 8"
MIXINGS = {
    "broyden": BROYDEN,
    "multisecant_default": "METHOD MULTISECANT_MIXING",
    # values of Marks and Luke: 8 stored steps, regularization 1e-4, R = 0.1, largest step 0.1 to 0.2
    "multisecant_paper": ("METHOD MULTISECANT_MIXING\n        NBUFFER 8\n        REGULARIZATION 1.0E-4\n"
                          "        R_FACTOR 0.1\n        MAX_STEP 0.2"),
    # default values of R_FACTOR and MAX_STEP before the change, only run with the change
    "multisecant_old_defaults": "METHOD MULTISECANT_MIXING\n        R_FACTOR 0.05\n        MAX_STEP 0.1",
}


def write_input(name, d, mixing, method="GPW", eps_scf="1.0E-7"):
    kinds = "".join(f"    &KIND {k}\n      BASIS_SET {b}\n      POTENTIAL {p}\n{extra}    &END KIND\n"
                    for k, b, p, extra in d["kinds"])
    kpoints = f"    &KPOINTS\n      SCHEME MONKHORST-PACK {d['kp']}\n    &END KPOINTS\n" if "kp" in d else ""
    uks = f"    MULTIPLICITY {d['uks']}\n    UKS\n" if "uks" in d else ""
    added = f"      ADDED_MOS {d['added']}\n" if "added" in d else ""
    coord = "\n".join("      " + line for line in d["coord"].split("\n"))
    text = f"""&GLOBAL
  PRINT_LEVEL LOW
  PROJECT {name}
  RUN_TYPE ENERGY
&END GLOBAL

&FORCE_EVAL
  METHOD QS
  &DFT
    BASIS_SET_FILE_NAME BASIS_MOLOPT
    POTENTIAL_FILE_NAME GTH_POTENTIALS
{uks}{kpoints}    &MGRID
      CUTOFF {d.get('cutoff', 300)}
      REL_CUTOFF 50
    &END MGRID
    &PRINT
      &E_DENSITY_CUBE OFF
      &END E_DENSITY_CUBE
    &END PRINT
    &QS
      EPS_DEFAULT 1.0E-12
      METHOD {method}
    &END QS
    &SCF
{added}      EPS_SCF {eps_scf}
      MAX_SCF 100
      SCF_GUESS ATOMIC
      &DIAGONALIZATION
      &END DIAGONALIZATION
      &MIXING
        {mixing}
      &END MIXING
      &PRINT
        &RESTART OFF
        &END RESTART
      &END PRINT
{d.get('smear', '')}    &END SCF
    &XC
      &XC_FUNCTIONAL PBE
      &END XC_FUNCTIONAL
    &END XC
  &END DFT
  &SUBSYS
    &CELL
      {d['cell']}
    &END CELL
    &COORD
{'      SCALED' + chr(10) if d.get('scaled') else ''}{coord}
    &END COORD
{kinds}  &END SUBSYS
&END FORCE_EVAL
"""
    with open(f"inputs/{name}.inp", "w") as f:
        f.write(text)


os.makedirs("inputs", exist_ok=True)
for systems, labels, name_list in ((SYSTEMS, list(MIXINGS), "names.txt"),
                                   (SECOND_SET, ["broyden", "multisecant_default"], "names_second_set.txt")):
    names = []
    for system, data in systems.items():
        for label in labels:
            names.append(f"{system}_{label}")
            write_input(names[-1], data, MIXINGS[label])
        names.append(f"{system}_reference")
        write_input(names[-1], data, BROYDEN, eps_scf="1.0E-9")
    with open(name_list, "w") as f:
        f.write("\n".join(names) + "\n")
    print(name_list, len(names), "inputs")
write_input("h2o_gapw_multisecant_default", SYSTEMS["h2o"], MIXINGS["multisecant_default"], "GAPW")
