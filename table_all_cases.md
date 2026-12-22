# All test cases

Every cell: SCF steps, then the energy difference to the reference in Ha. **Bold**: not converged, or the energy differs by more than 1e-06 Ha.

## First set

| setting | code | converged | converged to the reference energy |
|---|---|---|---|
| BROYDEN_MIXING (control) | the current CP2K master | 26 of 26 | 24 of 26 |
| BROYDEN_MIXING (control) | this pull request | 26 of 26 | 24 of 26 |
| MULTISECANT_MIXING, defaults | the current CP2K master | 3 of 26 | 0 of 26 |
| MULTISECANT_MIXING, defaults | this pull request | 26 of 26 | 24 of 26 |
| MULTISECANT_MIXING, values of the paper | the current CP2K master | 3 of 26 | 0 of 26 |
| MULTISECANT_MIXING, values of the paper | this pull request | 26 of 26 | 18 of 26 |
| MULTISECANT_MIXING, R_FACTOR 0.05, MAX_STEP 0.1 (old defaults) | this pull request | 24 of 26 | 9 of 26 |

### BROYDEN_MIXING (control)

| system | reference energy (Ha) | the current CP2K master, 1 rank | the current CP2K master, 2 ranks | this pull request, 1 rank | this pull request, 2 ranks |
|---|---|---|---|---|---|
| h2o | -17.21964064 | 16, +4.5e-07 | 16, +4.5e-07 | 16, +4.5e-07 | 16, +4.5e-07 |
| n2 | -19.89387285 | 15, -2.8e-07 | 15, -2.8e-07 | 15, -2.8e-07 | 15, -2.8e-07 |
| water_box_8 | -137.73199302 | 15, +2.1e-07 | 15, +2.1e-07 | 15, +2.1e-07 | 15, +2.1e-07 |
| si8 | -31.46770046 | 10, +1.9e-08 | 10, +1.9e-08 | 10, +1.9e-08 | 10, +1.9e-08 |
| si8_gamma | -31.11614896 | 10, +2.6e-08 | 10, +2.6e-08 | 10, +2.6e-08 | 10, +2.6e-08 |
| mgo8 | -317.73719433 | 11, +3.6e-08 | 11, +3.6e-08 | 11, +3.6e-08 | 11, +3.6e-08 |
| al4 | -8.28069890 | 8, +2.2e-07 | 8, +2.2e-07 | 8, +2.2e-07 | 8, +2.2e-07 |
| cu4 | -192.49645838 | 11, +4.4e-08 | 11, +4.4e-08 | 11, +4.4e-08 | 11, +4.4e-08 |
| graphene | -11.39201559 | 12, -3.7e-07 | 12, -3.7e-07 | 12, -3.7e-07 | 12, -3.7e-07 |
| o2_triplet | -31.92799292 | **14, +1.3e-06** | **14, +1.3e-06** | **14, +1.3e-06** | **14, +1.3e-06** |
| h2o_uks_singlet | -17.21964064 | 15, -9.6e-08 | 15, -9.6e-08 | 15, -9.6e-08 | 15, -9.6e-08 |
| fe2_bcc | -247.13559148 | 15, -8.9e-08 | 15, -8.9e-08 | 15, -8.9e-08 | 15, -8.9e-08 |
| al4_uks | -8.26425277 | 8, +1.8e-07 | 8, +1.8e-07 | 8, +1.8e-07 | 8, +1.8e-07 |

### MULTISECANT_MIXING, defaults

| system | reference energy (Ha) | the current CP2K master, 1 rank | the current CP2K master, 2 ranks | this pull request, 1 rank | this pull request, 2 ranks |
|---|---|---|---|---|---|
| h2o | -17.21964064 | **not converged (100 steps)** | **not converged (100 steps)** | 18, -2.5e-08 | 18, -2.5e-08 |
| n2 | -19.89387285 | **not converged (100 steps)** | **not converged (100 steps)** | 17, -1.7e-07 | 17, -1.7e-07 |
| water_box_8 | -137.73199302 | **not converged (100 steps)** | **not converged (100 steps)** | 16, -4.6e-07 | 16, -4.6e-07 |
| si8 | -31.46770046 | **not converged (100 steps)** | **not converged (100 steps)** | 9, -8.6e-09 | 9, -8.6e-09 |
| si8_gamma | -31.11614896 | **not converged (100 steps)** | **not converged (100 steps)** | 9, +1.0e-07 | 9, +1.0e-07 |
| mgo8 | -317.73719433 | **not converged (100 steps)** | **not converged (100 steps)** | **11, +1.4e-06** | **11, +1.4e-06** |
| al4 | -8.28069890 | **16, -3.6e-04** | **16, -3.6e-04** | 7, +6.8e-07 | 7, +6.8e-07 |
| cu4 | -192.49645838 | **not converged (100 steps)** | **not converged (100 steps)** | 11, -2.1e-08 | 11, -2.1e-08 |
| graphene | -11.39201559 | **not converged (100 steps)** | **not converged (100 steps)** | 12, -6.6e-07 | 12, -6.6e-07 |
| o2_triplet | -31.92799292 | **aborts (56 steps)** | **aborts (56 steps)** | 17, -5.6e-07 | 17, -5.6e-07 |
| h2o_uks_singlet | -17.21964064 | **not converged (100 steps)** | **not converged (100 steps)** | 16, +1.8e-08 | 16, +1.8e-08 |
| fe2_bcc | -247.13559148 | **not converged (100 steps)** | **aborts (72 steps)** | 21, -4.8e-07 | 21, -4.8e-07 |
| al4_uks | -8.26425277 | **not converged (100 steps)** | **36, -1.7e-04** | 8, +6.7e-08 | 8, +6.7e-08 |

### MULTISECANT_MIXING, values of the paper

| system | reference energy (Ha) | the current CP2K master, 1 rank | the current CP2K master, 2 ranks | this pull request, 1 rank | this pull request, 2 ranks |
|---|---|---|---|---|---|
| h2o | -17.21964064 | **not converged (100 steps)** | **not converged (100 steps)** | 27, +8.6e-08 | 27, +8.6e-08 |
| n2 | -19.89387285 | **not converged (100 steps)** | **not converged (100 steps)** | 23, -9.3e-07 | 23, -9.3e-07 |
| water_box_8 | -137.73199302 | **not converged (100 steps)** | **not converged (100 steps)** | **29, +1.8e-06** | **29, +1.8e-06** |
| si8 | -31.46770046 | **not converged (100 steps)** | **not converged (100 steps)** | 10, +2.3e-07 | 10, +2.3e-07 |
| si8_gamma | -31.11614896 | **not converged (100 steps)** | **not converged (100 steps)** | 11, +3.8e-07 | 11, +3.8e-07 |
| mgo8 | -317.73719433 | **not converged (100 steps)** | **not converged (100 steps)** | 13, -4.3e-07 | 13, -4.3e-07 |
| al4 | -8.28069890 | **not converged (100 steps)** | **not converged (100 steps)** | **8, -1.3e-06** | **8, -1.3e-06** |
| cu4 | -192.49645838 | **not converged (100 steps)** | **not converged (100 steps)** | 13, +4.7e-07 | 13, +4.7e-07 |
| graphene | -11.39201559 | **not converged (100 steps)** | **not converged (100 steps)** | 15, -2.5e-07 | 15, -2.5e-07 |
| o2_triplet | -31.92799292 | **46, -1.7e+07** | **aborts (40 steps)** | **24, +1.3e-06** | **24, +1.3e-06** |
| h2o_uks_singlet | -17.21964064 | **not converged (100 steps)** | **not converged (100 steps)** | **25, -1.7e-06** | **25, -1.7e-06** |
| fe2_bcc | -247.13559148 | **aborts (50 steps)** | **aborts (53 steps)** | 23, +1.5e-07 | 23, +1.5e-07 |
| al4_uks | -8.26425277 | **15, -4.4e-05** | **15, -4.4e-05** | 8, -8.8e-07 | 8, -8.8e-07 |

### MULTISECANT_MIXING, R_FACTOR 0.05, MAX_STEP 0.1 (old defaults)

| system | reference energy (Ha) | this pull request, 1 rank | this pull request, 2 ranks |
|---|---|---|---|
| h2o | -17.21964064 | **80, -2.3e-06** | **72, -1.7e-06** |
| n2 | -19.89387285 | **not converged (100 steps)** | **67, -3.2e-05** |
| water_box_8 | -137.73199302 | **not converged (100 steps)** | **79, -1.4e-05** |
| si8 | -31.46770046 | 11, +5.4e-07 | 11, +5.4e-07 |
| si8_gamma | -31.11614896 | 11, +7.8e-07 | 11, +7.8e-07 |
| mgo8 | -317.73719433 | **11, -1.0e-03** | **11, -1.0e-03** |
| al4 | -8.28069890 | 9, -6.7e-07 | 9, -6.7e-07 |
| cu4 | -192.49645838 | **13, +9.8e-06** | **13, +9.8e-06** |
| graphene | -11.39201559 | **8, +5.7e-04** | **8, +5.7e-04** |
| o2_triplet | -31.92799292 | **75, +4.3e-05** | **74, +3.4e-05** |
| h2o_uks_singlet | -17.21964064 | **70, -4.8e-06** | 63, +2.8e-07 |
| fe2_bcc | -247.13559148 | **73, +6.3e-05** | **75, +6.5e-05** |
| al4_uks | -8.26425277 | 8, -9.1e-07 | 8, -9.1e-07 |

## Second set

| setting | code | converged | converged to the reference energy |
|---|---|---|---|
| BROYDEN_MIXING (control) | the current CP2K master | 8 of 8 | 8 of 8 |
| BROYDEN_MIXING (control) | this pull request | 8 of 8 | 8 of 8 |
| MULTISECANT_MIXING, defaults | the current CP2K master | 0 of 8 | 0 of 8 |
| MULTISECANT_MIXING, defaults | this pull request | 8 of 8 | 8 of 8 |

### BROYDEN_MIXING (control)

| system | reference energy (Ha) | the current CP2K master, 2 ranks | this pull request, 2 ranks |
|---|---|---|---|
| nh3 | -11.73769966 | 17, +2.1e-08 | 17, +2.1e-08 |
| co | -21.66740086 | 15, +4.2e-07 | 15, +4.2e-07 |
| no_doublet | -25.87929578 | 27, -8.5e-09 | 27, -8.5e-09 |
| diamond8 | -45.52296680 | 8, -2.6e-09 | 8, -2.6e-09 |
| nacl8 | -251.69700043 | 11, -2.6e-07 | 11, -2.6e-07 |
| gaas8 | -323.66996949 | 12, -1.1e-07 | 12, -1.1e-07 |
| mg2_hcp | -126.56643045 | 10, +6.9e-08 | 10, +6.9e-08 |
| ni4 | -677.23559927 | 19, +3.2e-07 | 19, +3.2e-07 |

### MULTISECANT_MIXING, defaults

| system | reference energy (Ha) | the current CP2K master, 2 ranks | this pull request, 2 ranks |
|---|---|---|---|
| nh3 | -11.73769966 | **not converged (100 steps)** | 18, +6.0e-09 |
| co | -21.66740086 | **not converged (100 steps)** | 17, -3.1e-07 |
| no_doublet | -25.87929578 | **aborts (51 steps)** | 39, -8.3e-09 |
| diamond8 | -45.52296680 | **not converged (100 steps)** | 8, -1.4e-07 |
| nacl8 | -251.69700043 | **not converged (100 steps)** | 12, +2.8e-07 |
| gaas8 | -323.66996949 | **not converged (100 steps)** | 13, +2.4e-07 |
| mg2_hcp | -126.56643045 | **not converged (100 steps)** | 9, +2.2e-07 |
| ni4 | -677.23559927 | **aborts (72 steps)** | 20, -4.9e-07 |
