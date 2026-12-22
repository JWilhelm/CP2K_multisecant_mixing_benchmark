! Two density modes with a diagonal linear response, residual_i = -k_i*(rho_i - rho_final_i), mixed with the routine
! multisecant_mixing of CP2K. Stored history: one step along mode 1 only. Present residual: mode 2 only.
PROGRAM two_mode
   USE kinds, ONLY: dp
   USE message_passing, ONLY: mp_para_env_type, mp_world_finalize, mp_world_init
   USE qs_density_mixing_types, ONLY: cp_1d_z_p_type, mixing_storage_type
   USE qs_environment_types, ONLY: qs_environment_type
   USE qs_gspace_mixing_two_mode, ONLY: multisecant_mixing
   IMPLICIT NONE
   INTEGER, PARAMETER :: nbuffer = 5
   REAL(KIND=dp), PARAMETER :: k(2) = [1.0_dp, 3.0_dp], g2(2) = [1.0_dp, 2.0_dp]
   COMPLEX(KIND=dp) :: rho(2)
   INTEGER :: i, step
   TYPE(cp_1d_z_p_type), ALLOCATABLE :: density(:)
   TYPE(mixing_storage_type), POINTER :: store
   TYPE(mp_para_env_type), POINTER :: para_env
   TYPE(qs_environment_type), POINTER :: qs_env
   CHARACTER(LEN=20) :: arg

   NULLIFY (qs_env); ALLOCATE (para_env, store, density(1)); CALL mp_world_init(para_env)
   CALL GET_COMMAND_ARGUMENT(1, arg); READ (arg, *) store%r_step
   store%nbuffer = nbuffer; store%ncall = 1; store%reg_par = 1.0E-6_dp; store%sigma_max = 0.4_dp
   ALLOCATE (store%rhoin_buffer(nbuffer, 1), store%res_buffer(nbuffer, 1), store%rhoin(1), store%kerker_factor(2), density(1)%cc(2))
   ALLOCATE (store%rhoin(1)%cc(2)); store%kerker_factor = 1.0_dp
   DO i = 1, nbuffer
      ALLOCATE (store%rhoin_buffer(i, 1)%cc(2), store%res_buffer(i, 1)%cc(2))
      store%rhoin_buffer(i, 1)%cc = 0.0_dp; store%res_buffer(i, 1)%cc = 0.0_dp
   END DO
   ! final density is 0 in both modes; step 1: (1, 1), step 2 (present): (0, 1)
   store%rhoin_buffer(1, 1)%cc = [(1.0_dp, 0.0_dp), (1.0_dp, 0.0_dp)]
   store%res_buffer(1, 1)%cc = -k*store%rhoin_buffer(1, 1)%cc
   rho = [(0.0_dp, 0.0_dp), (1.0_dp, 0.0_dp)]
   store%rhoin_buffer(2, 1)%cc = rho
   WRITE (*, '(A)') ' step   rho(mode 1)   rho(mode 2)'
   WRITE (*, '(I5,2F14.8)') 0, REAL(rho)
   DO step = 1, 10
      density(1)%cc = rho - k*rho
      CALL multisecant_mixing(qs_env, store, density, para_env, g2)
      rho = density(1)%cc
      WRITE (*, '(I5,2F14.8)') step, REAL(rho)
   END DO
   CALL mp_world_finalize()
END PROGRAM
