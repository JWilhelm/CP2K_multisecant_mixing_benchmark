# CP2K: density mixing with MULTISECANT_MIXING

## What is wrong

`&SCF &MIXING METHOD MULTISECANT_MIXING` diverges for almost every system, and where it converges it gives a wrong energy. The method is described in L. D. Marks and D. R. Luke, Phys. Rev. B 78, 075114 (2008), arXiv:0801.3098. With the density ρ_n(G) of step n, its residual g_n(G) = output density − ρ_n(G) and the stored steps j, the next density is

    ρ_n+1 = ρ_n + p + σ K u
    p     = − Σ_j (ρ_j − ρ_n) z_j        step predicted by the stored steps
    u     = g_n − Σ_j (g_j − g_n) z_j    part of the residual not described by the stored steps

with the step size σ, the Kerker factor K(G) and coefficients z_j from a regularized least-squares fit of g_n by the g_j − g_n.

Errors in the routine `multisecant_mixing` (`src/qs_gspace_mixing.F`) of the current CP2K master:

1. u is subtracted instead of added. The arXiv version of the paper has this sign in its general formula, but it contradicts its own first step ρ + λ g; the later paper of Marks (arXiv:2104.04384, eqs. 8, 9, 13, 14) has the plus sign.
2. The scalar products are formed without the complex conjugate, and the coefficients z_j are complex. The densities are stored on one half of the reciprocal space, so the real part of a*(G) b(G) is needed.
3. The weight of the high G vectors multiplies the stored steps but not g_n, and it is not removed from the density step; its size is computed from squared norms multiplied by a norm instead of divided by it.
4. The Kerker factor also damps the predicted step p, which already contains the response of the density.
5. The total density and the magnetization density are fitted separately; for a closed-shell molecule with two spin channels the magnetization is zero and the fit divides by zero.
6. A constant 0.1 overrides `MAX_STEP`, so that larger values have no effect.
7. `NBUFFER` is documented as the number of previous steps, but one step fewer is used; with `NBUFFER 1` every step starts from the initial density.

The change also sets new default values, `MAX_STEP` 0.4 (was 0.1) and `R_FACTOR` 0 (was 0.05). R_FACTOR limits σ to R |p|/|g_n|, as in the paper. CP2K stops the SCF when the density matrix changes by less than `EPS_SCF` from step to step. With the old values σ becomes so small that this can happen far from the converged density: see the table "old defaults".

Lower bound of the step size: with R_FACTOR > 0, σ = R |p|/|g_n| is zero if g_n is orthogonal to all stored residual differences, because then p = 0. The density would never change again. Therefore σ is at least 0.1 MAX_STEP. `two_mode/` shows this case with two density modes, one stored step along mode 1 and a residual along mode 2, mixed with the routine of CP2K: without the lower bound the density stays constant, with it the density converges in three steps (`two_mode/output.txt`). A first version of this pull request had no lower bound; its results for the 52 runs with R_FACTOR > 0 were 18 of 26 (values of the paper) and 9 of 26 (old defaults) at the reference energy instead of 24 and 10. The energies with R_FACTOR 0 (default) are the same in all printed digits.

## Test sets

First set, fixed before the first run, no system removed: H2O, N2, a box of 8 water molecules, Si (8 atoms, `2x2x2` k-points and Γ point), MgO (8 atoms), Al (4 atoms), Cu (4 atoms), graphene, O2 triplet, H2O with two spin channels, ferromagnetic bcc Fe (2 atoms), Al with two spin channels. Every system runs on 1 and 2 MPI ranks.

Mixing settings: `BROYDEN_MIXING` as control; `MULTISECANT_MIXING` with default values; `MULTISECANT_MIXING` with the values of the paper (8 stored steps, regularization 1E-4, R_FACTOR 0.1, MAX_STEP 0.2); `MULTISECANT_MIXING` with the old default values of R_FACTOR and MAX_STEP. The last setting was added during the work and runs only with the change.

The new default values were chosen with trial runs on 11 systems of the first set (all except the water box and Fe). Therefore a second set was written afterwards, and no value was changed after its runs: NH3, CO, NO (doublet), diamond, NaCl, GaAs, hcp Mg, ferromagnetic fcc Ni, on 2 MPI ranks.

## What counts as right

EPS_SCF is 1E-7 and MAX_SCF 100. A run is right if the SCF converges and the total energy agrees within 1E-6 Ha with the reference, `BROYDEN_MIXING` with EPS_SCF 1E-9. The control also misses this limit for O2 (1.3E-6 Ha).

## Result

First set (13 systems on 1 and 2 MPI ranks, 26 runs for every setting):

| setting | code | converged | converged to the reference energy |
|---|---|---|---|
| BROYDEN_MIXING (control) | the current CP2K master | 26 of 26 | 24 of 26 |
| BROYDEN_MIXING (control) | this pull request | 26 of 26 | 24 of 26 |
| MULTISECANT_MIXING, defaults | the current CP2K master | 3 of 26 | 0 of 26 |
| MULTISECANT_MIXING, defaults | this pull request | 26 of 26 | 24 of 26 |
| MULTISECANT_MIXING, values of the paper | the current CP2K master | 3 of 26 | 0 of 26 |
| MULTISECANT_MIXING, values of the paper | this pull request | 26 of 26 | 24 of 26 |
| MULTISECANT_MIXING, R_FACTOR 0.05, MAX_STEP 0.1 (old defaults) | this pull request | 26 of 26 | 10 of 26 |

Second set (8 systems on 2 MPI ranks):

| setting | code | converged | converged to the reference energy |
|---|---|---|---|
| BROYDEN_MIXING (control) | the current CP2K master | 8 of 8 | 8 of 8 |
| BROYDEN_MIXING (control) | this pull request | 8 of 8 | 8 of 8 |
| MULTISECANT_MIXING, defaults | the current CP2K master | 0 of 8 | 0 of 8 |
| MULTISECANT_MIXING, defaults | this pull request | 8 of 8 | 8 of 8 |

With the change and default values, the two runs outside the limit are MgO on 1 and 2 ranks (1.4E-6 Ha). With the values of the paper they are the water box on 1 and 2 ranks (2.0E-6 Ha). MULTISECANT_MIXING needs about as many SCF steps as BROYDEN_MIXING (7 to 39 against 8 to 27).

All runs: [table_all_cases.md](table_all_cases.md). The energies of all `BROYDEN_MIXING` runs are identical to all printed digits with and without the change.

## Files

- `make_inputs.py` writes `inputs/`, `names.txt` and `names_second_set.txt`.
- `run_one.sh <code version> <input name> <MPI ranks>` runs one case; it needs `CP2K_EXE`, `CP2K_DATA_DIR` and the CP2K library of each code version in `libraries/<code version>/` (`current_master`, `pull_request`).
- `make_table.py` reads `outputs/` and writes `table_all_cases.md`.
- `outputs/current_master/`: the current CP2K master of 22 December 2026; `outputs/pull_request/`: the same with the change.
- `outputs/*/h2o_gapw_multisecant_default_n2.out`: GAPW, which the method does not support; before a failed assertion, now an error message.

Paths, account and host names in the outputs were replaced by neutral ones.
