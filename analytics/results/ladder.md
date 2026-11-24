# Attribution ladder

Mean R = -log10(max(error, 1e-8)) (8 = solved) and success rate per rung; gains are paired differences in mean R per training seed (3/4/5), * = 95% bootstrap interval excludes 0. Full numbers: gains.csv, arms.csv, tuned_bars.csv.

## Summary

| comparison | recipe | band | arms (cell x seed) | interval > 0 | interval < 0 |
|---|---|---|---|---|---|
| discovery | ppo_g12 | confirmation | 57 | 24 | 6 |
| discovery | ppo_g12 | confirmation_regen | 27 | 8 | 3 |
| discovery | ppo_res_e10 | confirmation | 72 | 6 | 22 |
| discovery | ppo_res_e10 | confirmation_regen | 18 | 0 | 6 |
| discovery | ppo_res_lstm | confirmation | 72 | 5 | 18 |
| discovery | ppo_res_lstm | confirmation_regen | 18 | 0 | 6 |
| feedback_det | ppo_g12 | confirmation | 57 | 5 | 2 |
| feedback_det | ppo_g12 | confirmation_regen | 27 | 5 | 1 |
| feedback_det | ppo_res_e10 | confirmation | 72 | 25 | 1 |
| feedback_det | ppo_res_e10 | confirmation_regen | 18 | 6 | 0 |
| feedback_det | ppo_res_lstm | confirmation | 72 | 21 | 0 |
| feedback_det | ppo_res_lstm | confirmation_regen | 18 | 2 | 0 |
| feedback_sampled | ppo_g12 | confirmation | 57 | 3 | 4 |
| feedback_sampled | ppo_g12 | confirmation_regen | 27 | 3 | 0 |
| feedback_sampled | ppo_res_e10 | confirmation | 72 | 30 | 2 |
| feedback_sampled | ppo_res_e10 | confirmation_regen | 18 | 5 | 1 |
| feedback_sampled | ppo_res_lstm | confirmation | 72 | 23 | 0 |
| feedback_sampled | ppo_res_lstm | confirmation_regen | 18 | 4 | 1 |
| vs_bar_det | ppo_g12 | confirmation | 57 | 24 | 6 |
| vs_bar_det | ppo_g12 | confirmation_regen | 27 | 12 | 2 |
| vs_bar_det | ppo_res_e10 | confirmation | 72 | 19 | 13 |
| vs_bar_det | ppo_res_e10 | confirmation_regen | 18 | 1 | 4 |
| vs_bar_det | ppo_res_lstm | confirmation | 72 | 13 | 9 |
| vs_bar_det | ppo_res_lstm | confirmation_regen | 18 | 0 | 4 |

## ues_f15_d20 (RastriginRotated), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.90 |
| R1 | static | 0.01 | -0.00 |
| R1 | static_t1 | 0.00 | -0.05 |
| R1 | static_t2 | 0.12 | 0.69 |
| R1 | static_t3 | 0.11 | 0.54 |
| R1 | static_t4 | 0.08 | 0.38 |
| R1 | static_t5 | 0.02 | -0.30 |
| R1 | static_t6 | 0.01 | -0.45 |
| R1 | static_t7 | 0.04 | -0.10 |
| R1 | static_t8 | 0.01 | -0.41 |
| R1 | static_t9 | 0.00 | -0.13 |
| R2 | sched3 | 0.38 | 2.92 |
| R2 | sched3_t1 | 0.19 | 1.25 |
| R2 | sched3_t2 | 0.37 | 2.84 |
| R2 | sched3_t3 | 0.65 | 5.17 |
| R2 | sched3_t4 | 0.32 | 2.41 |
| R2 | sched3_t5 | 0.57 | 4.42 |
| R2 | sched3_t6 | 0.26 | 1.86 |
| R2 | sched3_t7 | 0.36 | 2.78 |
| R2 | sched3_t8 | 0.29 | 2.13 |
| R2 | sched3_t9 | 0.30 | 2.19 |
| R4det | ppo_g12_s3 | 0.92 | 7.35 |
| R4sampled | ppo_g12_s3_stoch | 0.85 | 6.79 |
| R4det | ppo_g12_s4 | 0.88 | 7.04 |
| R4sampled | ppo_g12_s4_stoch | 0.79 | 6.40 |
| R4det | ppo_g12_s5 | 0.87 | 6.95 |
| R4sampled | ppo_g12_s5_stoch | 0.83 | 6.69 |
| R1p | rpmean_ppo_g12_s3 | 0.11 | 0.61 |
| R1p | rpmean_ppo_g12_s4 | 0.13 | 0.76 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -0.69 |
| R3a | rpmed_ppo_g12_s3 | 0.89 | 7.12 |
| R3a | rpmed_ppo_g12_s4 | 0.89 | 7.11 |
| R3a | rpmed_ppo_g12_s5 | 0.87 | 7.02 |
| R3a_budget | rpmedb_ppo_g12_s3 | 0.89 | 7.12 |
| R3a_budget | rpmedb_ppo_g12_s4 | 0.91 | 7.27 |
| R3a_budget | rpmedb_ppo_g12_s5 | 0.83 | 6.71 |
| R3b | rpyoke_ppo_g12_s3 | 0.83 | 6.62 |
| R3b | rpyoke_ppo_g12_s4 | 0.82 | 6.62 |
| R3b | rpyoke_ppo_g12_s5 | 0.78 | 6.36 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.59* |
| schedule_tuned | - | +4.48* |
| schedule_replay | ppo_g12 | +6.43* / +6.42* / +6.33* |
| discovery | ppo_g12 | +1.95* / +1.94* / +1.85* |
| feedback_det | ppo_g12 | +0.23 / -0.07 / -0.07 |
| feedback_sampled | ppo_g12 | +0.17 / -0.22 / +0.33 |
| noise | ppo_g12 | -0.50 / -0.48 / -0.66 |
| policy_mean | ppo_g12 | -0.08 / +0.07 / -1.38* |
| beyond_mean | ppo_g12 | +6.74* / +6.28* / +7.64* |
| vs_bar_det | ppo_g12 | +2.18* / +1.87* / +1.79* |
| vs_bar_sampled | ppo_g12 | +1.62* / +1.23* / +1.53* |
| vs_best10_det | ppo_g12 | +2.18* / +1.87* / +1.79* |
| total_det | ppo_g12 | +8.25* / +7.94* / +7.85* |
| clock | ppo_g12 | +0.00 / +0.17 / -0.31 |

## ues_f16_d20 (Weierstrass), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.54 |
| R1 | static | 0.34 | 4.45 |
| R1 | static_t1 | 0.59 | 5.64 |
| R1 | static_t2 | 0.39 | 4.88 |
| R1 | static_t3 | 0.48 | 5.20 |
| R1 | static_t4 | 0.28 | 4.58 |
| R1 | static_t5 | 0.40 | 4.58 |
| R1 | static_t6 | 0.41 | 4.78 |
| R1 | static_t7 | 0.35 | 4.91 |
| R1 | static_t8 | 0.53 | 5.69 |
| R1 | static_t9 | 0.45 | 5.11 |
| R2 | sched3 | 0.68 | 6.11 |
| R2 | sched3_t1 | 0.39 | 5.03 |
| R2 | sched3_t2 | 0.56 | 5.61 |
| R2 | sched3_t3 | 0.47 | 4.94 |
| R2 | sched3_t4 | 0.53 | 5.24 |
| R2 | sched3_t5 | 0.54 | 5.68 |
| R2 | sched3_t6 | 0.77 | 6.71 |
| R2 | sched3_t7 | 0.46 | 5.90 |
| R2 | sched3_t8 | 0.64 | 6.11 |
| R2 | sched3_t9 | 0.53 | 5.52 |
| R4det | ppo_g12_s3 | 0.76 | 6.71 |
| R4sampled | ppo_g12_s3_stoch | 0.72 | 6.43 |
| R4det | ppo_g12_s4 | 0.64 | 6.18 |
| R4sampled | ppo_g12_s4_stoch | 0.65 | 6.06 |
| R4det | ppo_g12_s5 | 0.77 | 6.78 |
| R4sampled | ppo_g12_s5_stoch | 0.69 | 6.57 |
| R1p | rpmean_ppo_g12_s3 | 0.02 | 1.12 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | 1.23 |
| R1p | rpmean_ppo_g12_s5 | 0.13 | 3.25 |
| R3a | rpmed_ppo_g12_s3 | 0.64 | 5.91 |
| R3a | rpmed_ppo_g12_s4 | 0.68 | 6.16 |
| R3a | rpmed_ppo_g12_s5 | 0.81 | 7.19 |
| R3b | rpyoke_ppo_g12_s3 | 0.54 | 5.62 |
| R3b | rpyoke_ppo_g12_s4 | 0.70 | 6.34 |
| R3b | rpyoke_ppo_g12_s5 | 0.63 | 6.52 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +5.10* |
| schedule_tuned | - | +0.47 |
| schedule_replay | ppo_g12 | +0.27 / +0.52 / +1.56* |
| discovery | ppo_g12 | -0.20 / +0.05 / +1.08* |
| feedback_det | ppo_g12 | +0.80* / +0.02 / -0.42 |
| feedback_sampled | ppo_g12 | +0.81* / -0.29 / +0.05 |
| noise | ppo_g12 | -0.28 / +0.18 / -0.68* |
| policy_mean | ppo_g12 | -4.51* / -4.41* / -2.39* |
| beyond_mean | ppo_g12 | +5.58* / +4.95* / +3.52* |
| vs_bar_det | ppo_g12 | +0.60 / +0.07 / +0.67* |
| vs_bar_sampled | ppo_g12 | +0.32 / -0.05 / +0.46 |
| vs_best10_det | ppo_g12 | +0.60* / +0.07 / +0.67* |
| total_det | ppo_g12 | +6.17* / +5.64* / +6.23* |

## ues_f17_d20 (Schaffers10), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.96 |
| R1 | static | 0.75 | 7.80 |
| R1 | static_t1 | 0.94 | 7.94 |
| R1 | static_t2 | 0.29 | 6.92 |
| R1 | static_t3 | 0.79 | 7.76 |
| R1 | static_t4 | 0.90 | 7.88 |
| R1 | static_t5 | 0.74 | 7.66 |
| R1 | static_t6 | 0.93 | 7.93 |
| R1 | static_t7 | 0.48 | 7.38 |
| R1 | static_t8 | 0.67 | 7.61 |
| R1 | static_t9 | 0.38 | 6.95 |
| R2 | sched3 | 0.88 | 7.85 |
| R2 | sched3_t1 | 0.89 | 7.83 |
| R2 | sched3_t2 | 0.91 | 7.89 |
| R2 | sched3_t3 | 0.90 | 7.82 |
| R2 | sched3_t4 | 0.94 | 7.93 |
| R2 | sched3_t5 | 0.92 | 7.91 |
| R2 | sched3_t6 | 0.92 | 7.92 |
| R2 | sched3_t7 | 0.95 | 7.94 |
| R2 | sched3_t8 | 0.80 | 7.75 |
| R2 | sched3_t9 | 0.90 | 7.90 |
| R4det | ppo_g12_s3 | 0.95 | 7.94 |
| R4sampled | ppo_g12_s3_stoch | 0.93 | 7.92 |
| R4det | ppo_g12_s4 | 0.98 | 7.94 |
| R4sampled | ppo_g12_s4_stoch | 0.96 | 7.96 |
| R4det | ppo_g12_s5 | 1.00 | 8.00 |
| R4sampled | ppo_g12_s5_stoch | 0.96 | 7.95 |
| R1p | rpmean_ppo_g12_s3 | 0.02 | 3.63 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | 1.55 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | 1.32 |
| R3a | rpmed_ppo_g12_s3 | 0.92 | 7.92 |
| R3a | rpmed_ppo_g12_s4 | 0.90 | 7.87 |
| R3a | rpmed_ppo_g12_s5 | 0.97 | 7.97 |
| R3b | rpyoke_ppo_g12_s3 | 0.95 | 7.95 |
| R3b | rpyoke_ppo_g12_s4 | 0.95 | 7.89 |
| R3b | rpyoke_ppo_g12_s5 | 0.94 | 7.88 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +6.98* |
| schedule_tuned | - | -0.01 |
| schedule_replay | ppo_g12 | -0.02 / -0.07 / +0.03 |
| discovery | ppo_g12 | -0.01 / -0.06 / +0.04 |
| feedback_det | ppo_g12 | +0.02 / +0.06 / +0.03 |
| feedback_sampled | ppo_g12 | -0.03 / +0.07 / +0.06 |
| noise | ppo_g12 | +0.03 / +0.02 / -0.09* |
| policy_mean | ppo_g12 | -4.31* / -6.39* / -6.62* |
| beyond_mean | ppo_g12 | +4.31* / +6.39* / +6.68* |
| vs_bar_det | ppo_g12 | +0.01 / +0.00 / +0.07* |
| vs_bar_sampled | ppo_g12 | -0.01 / +0.02 / +0.01 |
| vs_best10_det | ppo_g12 | +0.04 / +0.03 / +0.10* |
| total_det | ppo_g12 | +6.99* / +6.98* / +7.04* |

## ues_f18_d20 (Schaffers1000), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.21 |
| R1 | static | 0.14 | 5.72 |
| R1 | static_t1 | 0.59 | 7.32 |
| R1 | static_t2 | 0.21 | 5.95 |
| R1 | static_t3 | 0.58 | 7.18 |
| R1 | static_t4 | 0.67 | 7.28 |
| R1 | static_t5 | 0.05 | 5.18 |
| R1 | static_t6 | 0.11 | 5.85 |
| R1 | static_t7 | 0.48 | 6.94 |
| R1 | static_t8 | 0.21 | 5.56 |
| R1 | static_t9 | 0.24 | 6.36 |
| R2 | sched3 | 0.82 | 7.67 |
| R2 | sched3_t1 | 0.79 | 7.60 |
| R2 | sched3_t2 | 0.63 | 7.25 |
| R2 | sched3_t3 | 0.76 | 7.55 |
| R2 | sched3_t4 | 0.82 | 7.78 |
| R2 | sched3_t5 | 0.80 | 7.59 |
| R2 | sched3_t6 | 0.78 | 7.56 |
| R2 | sched3_t7 | 0.81 | 7.58 |
| R2 | sched3_t8 | 0.76 | 7.49 |
| R2 | sched3_t9 | 0.79 | 7.61 |
| R4det | ppo_g12_s3 | 0.83 | 7.78 |
| R4sampled | ppo_g12_s3_stoch | 0.83 | 7.75 |
| R4det | ppo_g12_s4 | 0.84 | 7.77 |
| R4sampled | ppo_g12_s4_stoch | 0.73 | 7.63 |
| R4det | ppo_g12_s5 | 0.79 | 7.66 |
| R4sampled | ppo_g12_s5_stoch | 0.81 | 7.64 |
| R1p | rpmean_ppo_g12_s3 | 0.02 | 1.67 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | 0.66 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | 1.70 |
| R3a | rpmed_ppo_g12_s3 | 0.87 | 7.83 |
| R3a | rpmed_ppo_g12_s4 | 0.83 | 7.73 |
| R3a | rpmed_ppo_g12_s5 | 0.79 | 7.59 |
| R3b | rpyoke_ppo_g12_s3 | 0.89 | 7.85 |
| R3b | rpyoke_ppo_g12_s4 | 0.81 | 7.70 |
| R3b | rpyoke_ppo_g12_s5 | 0.78 | 7.55 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +7.10* |
| schedule_tuned | - | +0.28* |
| schedule_replay | ppo_g12 | +0.52* / +0.41* / +0.28* |
| discovery | ppo_g12 | +0.24* / +0.14 / -0.00 |
| feedback_det | ppo_g12 | -0.05 / +0.04 / +0.06 |
| feedback_sampled | ppo_g12 | -0.09 / -0.07 / +0.09 |
| noise | ppo_g12 | +0.01 / -0.03 / -0.04 |
| policy_mean | ppo_g12 | -5.65* / -6.66* / -5.62* |
| beyond_mean | ppo_g12 | +6.12* / +7.11* / +5.96* |
| vs_bar_det | ppo_g12 | +0.19* / +0.17 / +0.06 |
| vs_bar_sampled | ppo_g12 | +0.16 / +0.04 / +0.05 |
| vs_best10_det | ppo_g12 | +0.29* / +0.28* / +0.17 |
| total_det | ppo_g12 | +7.57* / +7.55* / +7.44* |

## ues_f19_d20 (GriewankRosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 1.18 |
| R1 | static | 0.00 | 1.36 |
| R1 | static_t1 | 0.00 | 1.38 |
| R1 | static_t2 | 0.00 | 1.34 |
| R1 | static_t3 | 0.00 | 1.37 |
| R1 | static_t4 | 0.00 | 1.36 |
| R1 | static_t5 | 0.00 | 1.39 |
| R1 | static_t6 | 0.00 | 1.41 |
| R1 | static_t7 | 0.00 | 1.33 |
| R1 | static_t8 | 0.00 | 1.37 |
| R1 | static_t9 | 0.00 | 1.38 |
| R2 | sched3 | 0.00 | 1.42 |
| R2 | sched3_t1 | 0.00 | 1.46 |
| R2 | sched3_t2 | 0.00 | 1.47 |
| R2 | sched3_t3 | 0.00 | 1.41 |
| R2 | sched3_t4 | 0.00 | 1.42 |
| R2 | sched3_t5 | 0.00 | 1.41 |
| R2 | sched3_t6 | 0.00 | 1.44 |
| R2 | sched3_t7 | 0.00 | 1.41 |
| R2 | sched3_t8 | 0.00 | 1.43 |
| R2 | sched3_t9 | 0.00 | 1.47 |
| R4det | ppo_g12_s3 | 0.00 | 1.57 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | 1.54 |
| R4det | ppo_g12_s4 | 0.00 | 1.54 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | 1.52 |
| R4det | ppo_g12_s5 | 0.00 | 1.50 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | 1.50 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | 1.33 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | 1.27 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | 0.90 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | 1.57 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | 1.53 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | 1.49 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | 1.54 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | 1.48 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | 1.52 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.16* |
| schedule_tuned | - | +0.08* |
| schedule_replay | ppo_g12 | +0.22* / +0.19* / +0.15* |
| discovery | ppo_g12 | +0.14* / +0.11* / +0.07* |
| feedback_det | ppo_g12 | +0.00 / +0.01 / +0.01 |
| feedback_sampled | ppo_g12 | -0.00 / +0.04 / -0.02 |
| noise | ppo_g12 | -0.02 / -0.05 / +0.02 |
| policy_mean | ppo_g12 | -0.01 / -0.08* / -0.44* |
| beyond_mean | ppo_g12 | +0.24* / +0.27* / +0.60* |
| vs_bar_det | ppo_g12 | +0.15* / +0.11* / +0.08* |
| vs_bar_sampled | ppo_g12 | +0.12* / +0.10* / +0.08* |
| vs_best10_det | ppo_g12 | +0.15* / +0.11* / +0.08* |
| total_det | ppo_g12 | +0.39* / +0.36* / +0.32* |

## ues_f20_d20 (Schwefel), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.16 |
| R1 | static | 0.00 | -0.01 |
| R1 | static_t1 | 0.00 | -0.05 |
| R1 | static_t2 | 0.00 | -0.06 |
| R1 | static_t3 | 0.00 | -0.04 |
| R1 | static_t4 | 0.00 | -0.05 |
| R1 | static_t5 | 0.00 | -0.03 |
| R1 | static_t6 | 0.00 | -0.05 |
| R1 | static_t7 | 0.00 | -0.03 |
| R1 | static_t8 | 0.00 | -0.03 |
| R1 | static_t9 | 0.00 | -0.01 |
| R2 | sched3 | 0.00 | 0.14 |
| R2 | sched3_t1 | 0.00 | 0.01 |
| R2 | sched3_t2 | 0.00 | 0.01 |
| R2 | sched3_t3 | 0.00 | 0.11 |
| R2 | sched3_t4 | 0.00 | -0.01 |
| R2 | sched3_t5 | 0.00 | 0.15 |
| R2 | sched3_t6 | 0.00 | 0.01 |
| R2 | sched3_t7 | 0.00 | 0.01 |
| R2 | sched3_t8 | 0.00 | -0.00 |
| R2 | sched3_t9 | 0.00 | 0.07 |
| R4det | ppo_g12_s3 | 0.00 | 0.15 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | 0.15 |
| R4det | ppo_g12_s4 | 0.00 | 0.19 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | 0.21 |
| R4det | ppo_g12_s5 | 0.00 | 0.17 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | 0.19 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -0.06 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -0.01 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | 0.02 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | 0.13 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | 0.18 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | 0.20 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | 0.18 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | 0.20 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | 0.18 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.13* |
| schedule_tuned | - | +0.18* |
| schedule_replay | ppo_g12 | +0.16* / +0.22* / +0.24* |
| discovery | ppo_g12 | -0.02 / +0.03* / +0.05* |
| feedback_det | ppo_g12 | +0.03 / +0.01 / -0.03* |
| feedback_sampled | ppo_g12 | -0.03* / +0.01 / +0.01 |
| noise | ppo_g12 | +0.05* / +0.02 / -0.02 |
| policy_mean | ppo_g12 | -0.02* / +0.02* / +0.05* |
| beyond_mean | ppo_g12 | +0.21* / +0.20* / +0.15* |
| vs_bar_det | ppo_g12 | +0.01 / +0.04* / +0.02 |
| vs_bar_sampled | ppo_g12 | -0.00 / +0.06* / +0.04* |
| vs_best10_det | ppo_g12 | +0.01 / +0.04* / +0.02 |
| total_det | ppo_g12 | +0.32* / +0.35* / +0.33* |

## ues_f21_d20 (Gallagher101), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.41 | 3.05 |
| R1 | static | 0.51 | 4.39 |
| R1 | static_t1 | 0.49 | 4.05 |
| R1 | static_t2 | 0.45 | 3.79 |
| R1 | static_t3 | 0.48 | 3.68 |
| R1 | static_t4 | 0.54 | 4.25 |
| R1 | static_t5 | 0.45 | 3.49 |
| R1 | static_t6 | 0.49 | 3.86 |
| R1 | static_t7 | 0.41 | 3.12 |
| R1 | static_t8 | 0.46 | 3.56 |
| R1 | static_t9 | 0.46 | 3.71 |
| R2 | sched3 | 0.70 | 5.59 |
| R2 | sched3_t1 | 0.62 | 4.92 |
| R2 | sched3_t2 | 0.64 | 5.11 |
| R2 | sched3_t3 | 0.65 | 5.23 |
| R2 | sched3_t4 | 0.72 | 5.76 |
| R2 | sched3_t5 | 0.69 | 5.51 |
| R2 | sched3_t6 | 0.64 | 5.10 |
| R2 | sched3_t7 | 0.52 | 4.04 |
| R2 | sched3_t8 | 0.50 | 3.88 |
| R2 | sched3_t9 | 0.63 | 4.97 |
| R4det | ppo_g12_s3 | 0.63 | 4.99 |
| R4sampled | ppo_g12_s3_stoch | 0.52 | 4.13 |
| R4det | ppo_g12_s4 | 0.42 | 3.16 |
| R4sampled | ppo_g12_s4_stoch | 0.48 | 3.68 |
| R4det | ppo_g12_s5 | 0.43 | 3.51 |
| R4sampled | ppo_g12_s5_stoch | 0.45 | 3.50 |
| R1p | rpmean_ppo_g12_s3 | 0.41 | 3.05 |
| R1p | rpmean_ppo_g12_s4 | 0.41 | 3.05 |
| R1p | rpmean_ppo_g12_s5 | 0.44 | 3.40 |
| R3a | rpmed_ppo_g12_s3 | 0.61 | 4.83 |
| R3a | rpmed_ppo_g12_s4 | 0.47 | 3.59 |
| R3a | rpmed_ppo_g12_s5 | 0.42 | 3.49 |
| R3b | rpyoke_ppo_g12_s3 | 0.62 | 4.91 |
| R3b | rpyoke_ppo_g12_s4 | 0.47 | 3.58 |
| R3b | rpyoke_ppo_g12_s5 | 0.43 | 3.43 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.00* |
| schedule_tuned | - | +1.71* |
| schedule_replay | ppo_g12 | +0.78* / -0.45 / -0.56* |
| discovery | ppo_g12 | -0.93 / -2.16* / -2.27* |
| feedback_det | ppo_g12 | +0.16 / -0.44* / +0.02 |
| feedback_sampled | ppo_g12 | -0.78* / +0.10 / +0.08 |
| noise | ppo_g12 | +0.08 / -0.02 / -0.06 |
| policy_mean | ppo_g12 | -1.00* / -1.00* / -0.64* |
| beyond_mean | ppo_g12 | +1.94* / +0.11* / +0.11 |
| vs_bar_det | ppo_g12 | -0.77 / -2.60* / -2.25* |
| vs_bar_sampled | ppo_g12 | -1.63* / -2.08* / -2.26* |
| vs_best10_det | ppo_g12 | -0.77 / -2.60* / -2.25* |
| total_det | ppo_g12 | +1.94* / +0.11* / +0.47* |

## ues_f22_d20 (Gallagher21), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.09 | 0.31 |
| R1 | static | 0.06 | 0.36 |
| R1 | static_t1 | 0.10 | 0.56 |
| R1 | static_t2 | 0.09 | 0.32 |
| R1 | static_t3 | 0.10 | 0.45 |
| R1 | static_t4 | 0.06 | 0.40 |
| R1 | static_t5 | 0.09 | 0.47 |
| R1 | static_t6 | 0.10 | 0.58 |
| R1 | static_t7 | 0.06 | 0.37 |
| R1 | static_t8 | 0.06 | 0.38 |
| R1 | static_t9 | 0.09 | 0.34 |
| R2 | sched3 | 0.09 | 0.40 |
| R2 | sched3_t1 | 0.09 | 0.57 |
| R2 | sched3_t2 | 0.09 | 0.37 |
| R2 | sched3_t3 | 0.12 | 0.63 |
| R2 | sched3_t4 | 0.09 | 0.50 |
| R2 | sched3_t5 | 0.09 | 0.47 |
| R2 | sched3_t6 | 0.11 | 0.56 |
| R2 | sched3_t7 | 0.09 | 0.47 |
| R2 | sched3_t8 | 0.09 | 0.44 |
| R2 | sched3_t9 | 0.09 | 0.43 |
| R4det | ppo_g12_s3 | 0.12 | 0.79 |
| R4sampled | ppo_g12_s3_stoch | 0.10 | 0.65 |
| R4det | ppo_g12_s4 | 0.09 | 0.31 |
| R4sampled | ppo_g12_s4_stoch | 0.09 | 0.31 |
| R4det | ppo_g12_s5 | 0.09 | 0.53 |
| R4sampled | ppo_g12_s5_stoch | 0.09 | 0.59 |
| R1p | rpmean_ppo_g12_s3 | 0.09 | 0.44 |
| R1p | rpmean_ppo_g12_s4 | 0.09 | 0.31 |
| R1p | rpmean_ppo_g12_s5 | 0.06 | 0.46 |
| R3a | rpmed_ppo_g12_s3 | 0.10 | 0.57 |
| R3a | rpmed_ppo_g12_s4 | 0.09 | 0.31 |
| R3a | rpmed_ppo_g12_s5 | 0.09 | 0.54 |
| R3b | rpyoke_ppo_g12_s3 | 0.12 | 0.80 |
| R3b | rpyoke_ppo_g12_s4 | 0.09 | 0.31 |
| R3b | rpyoke_ppo_g12_s5 | 0.09 | 0.55 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.24* |
| schedule_tuned | - | +0.07 |
| schedule_replay | ppo_g12 | +0.01 / -0.24* / -0.02 |
| discovery | ppo_g12 | -0.06 / -0.31* / -0.09 |
| feedback_det | ppo_g12 | +0.22 / +0.00 / -0.01 |
| feedback_sampled | ppo_g12 | -0.15 / -0.00 / +0.04 |
| noise | ppo_g12 | +0.22 / +0.00 / +0.02 |
| policy_mean | ppo_g12 | -0.12 / -0.24* / -0.10 |
| beyond_mean | ppo_g12 | +0.36* / -0.00 / +0.07* |
| vs_bar_det | ppo_g12 | +0.17 / -0.31* / -0.10 |
| vs_bar_sampled | ppo_g12 | +0.02 / -0.31* / -0.04 |
| vs_best10_det | ppo_g12 | +0.17 / -0.31* / -0.10 |
| total_det | ppo_g12 | +0.48* / +0.00 / +0.21* |

## ues_f23_d20 (Katsuura), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 1.50 |
| R1 | static | 0.20 | 4.11 |
| R1 | static_t1 | 0.12 | 3.74 |
| R1 | static_t2 | 0.24 | 4.93 |
| R1 | static_t3 | 0.21 | 4.02 |
| R1 | static_t4 | 0.29 | 4.48 |
| R1 | static_t5 | 0.06 | 3.01 |
| R1 | static_t6 | 0.09 | 4.09 |
| R1 | static_t7 | 0.11 | 3.42 |
| R1 | static_t8 | 0.03 | 2.98 |
| R1 | static_t9 | 0.11 | 3.72 |
| R2 | sched3 | 0.57 | 5.79 |
| R2 | sched3_t1 | 0.75 | 6.82 |
| R2 | sched3_t2 | 0.80 | 6.99 |
| R2 | sched3_t3 | 0.71 | 6.53 |
| R2 | sched3_t4 | 0.42 | 5.24 |
| R2 | sched3_t5 | 0.61 | 6.06 |
| R2 | sched3_t6 | 0.61 | 6.13 |
| R2 | sched3_t7 | 0.78 | 6.94 |
| R2 | sched3_t8 | 0.46 | 5.17 |
| R2 | sched3_t9 | 0.55 | 5.66 |
| R4det | ppo_g12_s3 | 0.73 | 6.75 |
| R4sampled | ppo_g12_s3_stoch | 0.74 | 6.90 |
| R4det | ppo_g12_s4 | 0.79 | 7.01 |
| R4sampled | ppo_g12_s4_stoch | 0.84 | 7.17 |
| R4det | ppo_g12_s5 | 0.76 | 6.93 |
| R4sampled | ppo_g12_s5_stoch | 0.85 | 7.32 |
| R1p | rpmean_ppo_g12_s3 | 0.01 | 1.89 |
| R1p | rpmean_ppo_g12_s4 | 0.09 | 2.28 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | 1.54 |
| R3a | rpmed_ppo_g12_s3 | 0.69 | 6.82 |
| R3a | rpmed_ppo_g12_s4 | 0.82 | 7.24 |
| R3a | rpmed_ppo_g12_s5 | 0.84 | 7.24 |
| R3a_budget | rpmedb_ppo_g12_s3 | 0.64 | 6.25 |
| R3a_budget | rpmedb_ppo_g12_s4 | 0.80 | 7.08 |
| R3a_budget | rpmedb_ppo_g12_s5 | 0.77 | 6.90 |
| R3b | rpyoke_ppo_g12_s3 | 0.79 | 6.96 |
| R3b | rpyoke_ppo_g12_s4 | 0.84 | 7.17 |
| R3b | rpyoke_ppo_g12_s5 | 0.85 | 7.27 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.42* |
| schedule_tuned | - | +1.90* |
| schedule_replay | ppo_g12 | +1.90* / +2.32* / +2.31* |
| discovery | ppo_g12 | -0.00 / +0.42 / +0.41 |
| feedback_det | ppo_g12 | -0.07 / -0.23 / -0.31 |
| feedback_sampled | ppo_g12 | -0.06 / +0.00 / +0.05 |
| noise | ppo_g12 | +0.14 / -0.08 / +0.03 |
| policy_mean | ppo_g12 | -3.04* / -2.64* / -3.38* |
| beyond_mean | ppo_g12 | +4.86* / +4.73* / +5.39* |
| vs_bar_det | ppo_g12 | -0.07 / +0.18 / +0.10 |
| vs_bar_sampled | ppo_g12 | +0.08 / +0.34 / +0.49* |
| vs_best10_det | ppo_g12 | -0.07 / +0.18 / +0.10 |
| total_det | ppo_g12 | +5.25* / +5.50* / +5.42* |
| clock | ppo_g12 | -0.57* / -0.17 / -0.34 |

## ues_f24_d20 (LunacekBiRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.90 |
| R1 | static | 0.00 | -0.95 |
| R1 | static_t1 | 0.00 | -0.89 |
| R1 | static_t2 | 0.00 | -0.90 |
| R1 | static_t3 | 0.00 | -0.83 |
| R1 | static_t4 | 0.00 | -0.91 |
| R1 | static_t5 | 0.00 | -0.84 |
| R1 | static_t6 | 0.00 | -0.92 |
| R1 | static_t7 | 0.00 | -0.83 |
| R1 | static_t8 | 0.00 | -0.86 |
| R1 | static_t9 | 0.00 | -0.81 |
| R2 | sched3 | 0.00 | -0.77 |
| R2 | sched3_t1 | 0.00 | -0.72 |
| R2 | sched3_t2 | 0.00 | -0.77 |
| R2 | sched3_t3 | 0.00 | -0.83 |
| R2 | sched3_t4 | 0.00 | -0.79 |
| R2 | sched3_t5 | 0.00 | -0.74 |
| R2 | sched3_t6 | 0.00 | -0.84 |
| R2 | sched3_t7 | 0.00 | -0.73 |
| R2 | sched3_t8 | 0.00 | -0.73 |
| R2 | sched3_t9 | 0.00 | -0.74 |
| R4det | ppo_g12_s3 | 0.00 | -0.52 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -0.57 |
| R4det | ppo_g12_s4 | 0.00 | -0.46 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -0.48 |
| R4det | ppo_g12_s5 | 0.00 | -0.49 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -0.53 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -0.67 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -0.87 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -0.77 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -0.60 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -0.49 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -0.43 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -0.50 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -0.50 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -0.43 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.07* |
| schedule_tuned | - | +0.11* |
| schedule_replay | ppo_g12 | +0.22* / +0.34* / +0.40* |
| discovery | ppo_g12 | +0.11* / +0.23* / +0.29* |
| feedback_det | ppo_g12 | +0.08 / +0.03 / -0.06 |
| feedback_sampled | ppo_g12 | -0.06 / +0.01 / -0.09 |
| noise | ppo_g12 | +0.10* / -0.01 / -0.01 |
| policy_mean | ppo_g12 | +0.16* / -0.04 / +0.05 |
| beyond_mean | ppo_g12 | +0.14* / +0.41* / +0.28* |
| vs_bar_det | ppo_g12 | +0.19* / +0.26* / +0.23* |
| vs_bar_sampled | ppo_g12 | +0.15* / +0.23* / +0.19* |
| vs_best10_det | ppo_g12 | +0.21* / +0.28* / +0.24* |
| total_det | ppo_g12 | +0.37* / +0.44* / +0.41* |

## ues_cec22_f02_d20 (CEC22-Rosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.35 | 1.78 |
| R1 | static | 0.73 | 5.87 |
| R1 | static_t1 | 0.83 | 6.86 |
| R1 | static_t2 | 0.73 | 5.67 |
| R1 | static_t3 | 0.80 | 6.20 |
| R1 | static_t4 | 0.75 | 5.63 |
| R1 | static_t5 | 0.98 | 7.86 |
| R1 | static_t6 | 0.67 | 5.30 |
| R1 | static_t7 | 0.90 | 7.12 |
| R1 | static_t8 | 0.73 | 5.43 |
| R1 | static_t9 | 0.80 | 6.23 |
| R2 | sched3 | 0.63 | 4.62 |
| R2 | sched3_t1 | 0.87 | 6.99 |
| R2 | sched3_t2 | 0.92 | 7.21 |
| R2 | sched3_t3 | 0.92 | 7.26 |
| R2 | sched3_t4 | 0.88 | 6.91 |
| R2 | sched3_t5 | 0.98 | 7.86 |
| R2 | sched3_t6 | 0.67 | 5.30 |
| R2 | sched3_t7 | 0.80 | 6.39 |
| R2 | sched3_t8 | 0.72 | 5.43 |
| R2 | sched3_t9 | 0.98 | 7.85 |
| R4det | ppo_g12_s3 | 0.97 | 7.68 |
| R4sampled | ppo_g12_s3_stoch | 0.92 | 7.21 |
| R4det | ppo_g12_s4 | 0.97 | 7.73 |
| R4sampled | ppo_g12_s4_stoch | 0.95 | 7.52 |
| R4det | ppo_g12_s5 | 0.95 | 7.66 |
| R4sampled | ppo_g12_s5_stoch | 1.00 | 8.00 |
| R1p | rpmean_ppo_g12_s3 | 0.77 | 6.48 |
| R1p | rpmean_ppo_g12_s4 | 0.38 | 2.08 |
| R1p | rpmean_ppo_g12_s5 | 0.90 | 7.58 |
| R3a | rpmed_ppo_g12_s3 | 0.70 | 5.98 |
| R3a | rpmed_ppo_g12_s4 | 0.92 | 7.42 |
| R3a | rpmed_ppo_g12_s5 | 0.88 | 7.32 |
| R3b | rpyoke_ppo_g12_s3 | 0.77 | 6.41 |
| R3b | rpyoke_ppo_g12_s4 | 0.95 | 7.55 |
| R3b | rpyoke_ppo_g12_s5 | 0.93 | 7.64 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +6.07* |
| schedule_tuned | - | -0.60 |
| schedule_replay | ppo_g12 | -1.88* / -0.43 / -0.54 |
| discovery | ppo_g12 | -1.27* / +0.17 / +0.07 |
| feedback_det | ppo_g12 | +1.70* / +0.30 / +0.34 |
| feedback_sampled | ppo_g12 | +0.80 / -0.03 / +0.35* |
| noise | ppo_g12 | +0.43 / +0.13 / +0.32 |
| policy_mean | ppo_g12 | -1.38* / -5.78* / -0.28 |
| beyond_mean | ppo_g12 | +1.20* / +5.64* / +0.08 |
| vs_bar_det | ppo_g12 | +0.42 / +0.47 / +0.41 |
| vs_bar_sampled | ppo_g12 | -0.04 / +0.26 / +0.74* |
| vs_best10_det | ppo_g12 | +0.42 / +0.47 / +0.41 |
| total_det | ppo_g12 | +5.89* / +5.94* / +5.88* |

## ues_cec22_f02_d20 (CEC22-Rosenbrock), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.59 | 4.31 |
| R1 | static | 0.85 | 6.72 |
| R1 | static_t1 | 0.76 | 5.95 |
| R1 | static_t2 | 0.81 | 6.41 |
| R1 | static_t3 | 0.90 | 7.12 |
| R1 | static_t4 | 0.73 | 5.75 |
| R1 | static_t5 | 0.88 | 6.97 |
| R1 | static_t6 | 0.84 | 6.57 |
| R1 | static_t7 | 0.82 | 6.53 |
| R1 | static_t8 | 0.84 | 6.56 |
| R1 | static_t9 | 0.77 | 5.99 |
| R2 | sched3 | 0.70 | 5.33 |
| R2 | sched3_t1 | 0.79 | 6.29 |
| R2 | sched3_t2 | 0.84 | 6.58 |
| R2 | sched3_t3 | 0.90 | 7.10 |
| R2 | sched3_t4 | 0.79 | 6.17 |
| R2 | sched3_t5 | 0.88 | 6.97 |
| R2 | sched3_t6 | 0.84 | 6.57 |
| R2 | sched3_t7 | 0.84 | 6.61 |
| R2 | sched3_t8 | 0.73 | 5.59 |
| R2 | sched3_t9 | 0.79 | 6.23 |
| R4det | ppo_g12_s3 | 0.95 | 7.58 |
| R4sampled | ppo_g12_s3_stoch | 0.92 | 7.33 |
| R4det | ppo_g12_s4 | 0.90 | 7.16 |
| R4sampled | ppo_g12_s4_stoch | 0.93 | 7.37 |
| R4det | ppo_g12_s5 | 0.98 | 7.82 |
| R4sampled | ppo_g12_s5_stoch | 0.97 | 7.72 |
| R1p | rpmean_ppo_g12_s3 | 0.73 | 5.88 |
| R1p | rpmean_ppo_g12_s4 | 0.65 | 4.95 |
| R1p | rpmean_ppo_g12_s5 | 0.80 | 6.62 |
| R3a | rpmed_ppo_g12_s3 | 0.82 | 6.63 |
| R3a | rpmed_ppo_g12_s4 | 0.90 | 7.17 |
| R3a | rpmed_ppo_g12_s5 | 0.90 | 7.36 |
| R3b | rpyoke_ppo_g12_s3 | 0.83 | 6.84 |
| R3b | rpyoke_ppo_g12_s4 | 0.90 | 7.25 |
| R3b | rpyoke_ppo_g12_s5 | 0.87 | 7.03 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.66* |
| schedule_tuned | - | +0.13 |
| schedule_replay | ppo_g12 | -0.34 / +0.20 / +0.38 |
| discovery | ppo_g12 | -0.47* / +0.07 / +0.26 |
| feedback_det | ppo_g12 | +0.95* / -0.01 / +0.46 |
| feedback_sampled | ppo_g12 | +0.49 / +0.12 / +0.70* |
| noise | ppo_g12 | +0.21 / +0.08 / -0.33* |
| policy_mean | ppo_g12 | -1.09* / -2.02* / -0.35 |
| beyond_mean | ppo_g12 | +1.69* / +2.21* / +1.20* |
| vs_bar_det | ppo_g12 | +0.48 / +0.06 / +0.72* |
| vs_bar_sampled | ppo_g12 | +0.23 / +0.27 / +0.62* |
| vs_best10_det | ppo_g12 | +0.48 / +0.06 / +0.72* |
| total_det | ppo_g12 | +3.27* / +2.85* / +3.51* |

## ues_cec22_f04_d20 (CEC22-StepRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.45 |
| R1 | static | 0.00 | -0.33 |
| R1 | static_t1 | 0.12 | 0.82 |
| R1 | static_t2 | 0.15 | 0.78 |
| R1 | static_t3 | 0.20 | 2.01 |
| R1 | static_t4 | 0.00 | -0.40 |
| R1 | static_t5 | 0.00 | -0.07 |
| R1 | static_t6 | 0.03 | -0.03 |
| R1 | static_t7 | 0.37 | 2.85 |
| R1 | static_t8 | 0.00 | -0.44 |
| R1 | static_t9 | 0.18 | 1.29 |
| R2 | sched3 | 0.05 | 0.15 |
| R2 | sched3_t1 | 0.30 | 2.29 |
| R2 | sched3_t2 | 0.43 | 3.40 |
| R2 | sched3_t3 | 0.62 | 4.96 |
| R2 | sched3_t4 | 0.58 | 4.65 |
| R2 | sched3_t5 | 0.63 | 5.05 |
| R2 | sched3_t6 | 0.43 | 3.38 |
| R2 | sched3_t7 | 0.33 | 2.57 |
| R2 | sched3_t8 | 0.27 | 1.98 |
| R2 | sched3_t9 | 0.50 | 3.93 |
| R4det | ppo_g12_s3 | 0.82 | 6.53 |
| R4sampled | ppo_g12_s3_stoch | 0.83 | 6.66 |
| R4det | ppo_g12_s4 | 0.88 | 7.06 |
| R4sampled | ppo_g12_s4_stoch | 0.88 | 7.07 |
| R4det | ppo_g12_s5 | 0.78 | 6.26 |
| R4sampled | ppo_g12_s5_stoch | 0.78 | 6.25 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.29 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -1.07 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -1.54 |
| R3a | rpmed_ppo_g12_s3 | 0.90 | 7.19 |
| R3a | rpmed_ppo_g12_s4 | 0.85 | 6.92 |
| R3a | rpmed_ppo_g12_s5 | 0.87 | 6.93 |
| R3a_budget | rpmedb_ppo_g12_s3 | 0.80 | 6.39 |
| R3a_budget | rpmedb_ppo_g12_s4 | 0.77 | 6.60 |
| R3a_budget | rpmedb_ppo_g12_s5 | 0.88 | 7.06 |
| R3b | rpyoke_ppo_g12_s3 | 0.82 | 6.52 |
| R3b | rpyoke_ppo_g12_s4 | 0.82 | 6.53 |
| R3b | rpyoke_ppo_g12_s5 | 0.77 | 6.12 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.46* |
| schedule_tuned | - | +3.04* |
| schedule_replay | ppo_g12 | +5.18* / +4.91* / +4.92* |
| discovery | ppo_g12 | +2.14* / +1.87* / +1.88* |
| feedback_det | ppo_g12 | -0.66 / +0.13 / -0.67 |
| feedback_sampled | ppo_g12 | +0.14 / +0.53 / +0.13 |
| noise | ppo_g12 | -0.67 / -0.39 / -0.81 |
| policy_mean | ppo_g12 | -3.31* / -3.09* / -3.55* |
| beyond_mean | ppo_g12 | +7.83* / +8.13* / +7.80* |
| vs_bar_det | ppo_g12 | +1.48* / +2.01* / +1.21 |
| vs_bar_sampled | ppo_g12 | +1.61* / +2.02* / +1.20 |
| vs_best10_det | ppo_g12 | +1.48* / +2.01* / +1.21 |
| total_det | ppo_g12 | +7.98* / +8.51* / +7.71* |
| clock | ppo_g12 | -0.80* / -0.32* / +0.13 |

## ues_cec22_f04_d20 (CEC22-StepRastrigin), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.43 |
| R1 | static | 0.10 | 0.72 |
| R1 | static_t1 | 0.15 | 1.15 |
| R1 | static_t2 | 0.18 | 1.07 |
| R1 | static_t3 | 0.26 | 2.86 |
| R1 | static_t4 | 0.12 | 0.89 |
| R1 | static_t5 | 0.00 | 0.22 |
| R1 | static_t6 | 0.11 | 0.70 |
| R1 | static_t7 | 0.48 | 3.98 |
| R1 | static_t8 | 0.02 | -0.20 |
| R1 | static_t9 | 0.29 | 2.22 |
| R2 | sched3 | 0.18 | 1.28 |
| R2 | sched3_t1 | 0.40 | 3.10 |
| R2 | sched3_t2 | 0.51 | 4.03 |
| R2 | sched3_t3 | 0.76 | 6.18 |
| R2 | sched3_t4 | 0.75 | 5.98 |
| R2 | sched3_t5 | 0.80 | 6.38 |
| R2 | sched3_t6 | 0.66 | 5.39 |
| R2 | sched3_t7 | 0.53 | 4.18 |
| R2 | sched3_t8 | 0.42 | 3.30 |
| R2 | sched3_t9 | 0.67 | 5.34 |
| R4det | ppo_g12_s3 | 0.94 | 7.52 |
| R4sampled | ppo_g12_s3_stoch | 0.92 | 7.35 |
| R4det | ppo_g12_s4 | 0.92 | 7.36 |
| R4sampled | ppo_g12_s4_stoch | 0.93 | 7.44 |
| R4det | ppo_g12_s5 | 0.91 | 7.27 |
| R4sampled | ppo_g12_s5_stoch | 0.88 | 7.04 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.30 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -1.06 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -1.58 |
| R3a | rpmed_ppo_g12_s3 | 0.87 | 6.96 |
| R3a | rpmed_ppo_g12_s4 | 0.94 | 7.59 |
| R3a | rpmed_ppo_g12_s5 | 0.92 | 7.36 |
| R3a_budget | rpmedb_ppo_g12_s3 | 0.90 | 7.19 |
| R3a_budget | rpmedb_ppo_g12_s4 | 0.86 | 7.33 |
| R3a_budget | rpmedb_ppo_g12_s5 | 0.89 | 7.11 |
| R3b | rpyoke_ppo_g12_s3 | 0.90 | 7.20 |
| R3b | rpyoke_ppo_g12_s4 | 0.89 | 7.27 |
| R3b | rpyoke_ppo_g12_s5 | 0.89 | 7.11 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +4.30* |
| schedule_tuned | - | +3.51* |
| schedule_replay | ppo_g12 | +4.09* / +4.73* / +4.49* |
| discovery | ppo_g12 | +0.58 / +1.21* / +0.98* |
| feedback_det | ppo_g12 | +0.56 / -0.23 / -0.08 |
| feedback_sampled | ppo_g12 | +0.15 / +0.16 / -0.08 |
| noise | ppo_g12 | +0.24 / -0.32 / -0.24 |
| policy_mean | ppo_g12 | -4.16* / -3.93* / -4.45* |
| beyond_mean | ppo_g12 | +8.81* / +8.42* / +8.86* |
| vs_bar_det | ppo_g12 | +1.14* / +0.98* / +0.89* |
| vs_bar_sampled | ppo_g12 | +0.97* / +1.06* / +0.66 |
| vs_best10_det | ppo_g12 | +1.14* / +0.98* / +0.89* |
| total_det | ppo_g12 | +8.95* / +8.79* / +8.71* |
| clock | ppo_g12 | +0.24 / -0.26* / -0.24 |

## ues_cec22_f06_d20 (CEC22-HF02), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.30 |
| R1 | static | 0.00 | -1.07 |
| R1 | static_t1 | 0.00 | -0.88 |
| R1 | static_t2 | 0.00 | -0.50 |
| R1 | static_t3 | 0.00 | -0.99 |
| R1 | static_t4 | 0.00 | -0.74 |
| R1 | static_t5 | 0.00 | -0.43 |
| R1 | static_t6 | 0.00 | 0.07 |
| R1 | static_t7 | 0.00 | -0.40 |
| R1 | static_t8 | 0.00 | -0.51 |
| R1 | static_t9 | 0.00 | -0.89 |
| R2 | sched3 | 0.00 | 0.03 |
| R2 | sched3_t1 | 0.00 | -0.37 |
| R2 | sched3_t2 | 0.00 | 0.01 |
| R2 | sched3_t3 | 0.00 | -0.09 |
| R2 | sched3_t4 | 0.00 | -0.12 |
| R2 | sched3_t5 | 0.00 | 0.15 |
| R2 | sched3_t6 | 0.00 | 0.13 |
| R2 | sched3_t7 | 0.00 | -0.33 |
| R2 | sched3_t8 | 0.00 | 0.10 |
| R2 | sched3_t9 | 0.00 | -0.12 |
| R4det | ppo_g12_s3 | 0.00 | 0.26 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | 0.24 |
| R4det | ppo_g12_s4 | 0.00 | 0.15 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | 0.25 |
| R4det | ppo_g12_s5 | 0.00 | 0.23 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | 0.20 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.24 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -0.66 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -0.78 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | 0.27 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | 0.18 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | 0.08 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | 0.20 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | 0.13 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | 0.17 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.79* |
| schedule_tuned | - | +0.54* |
| schedule_replay | ppo_g12 | +0.77* / +0.68* / +0.59* |
| discovery | ppo_g12 | +0.24* / +0.14* / +0.05 |
| feedback_det | ppo_g12 | -0.01 / -0.03 / +0.14* |
| feedback_sampled | ppo_g12 | +0.03 / +0.12* / +0.03 |
| noise | ppo_g12 | -0.06 / -0.05 / +0.09 |
| policy_mean | ppo_g12 | -0.73* / -0.16* / -0.27* |
| beyond_mean | ppo_g12 | +1.49* / +0.81* / +1.00* |
| vs_bar_det | ppo_g12 | +0.23* / +0.12* / +0.20* |
| vs_bar_sampled | ppo_g12 | +0.21* / +0.22* / +0.17* |
| vs_best10_det | ppo_g12 | +0.13 / +0.02 / +0.10 |
| total_det | ppo_g12 | +1.55* / +1.45* / +1.52* |

## ues_cec22_f06_d20 (CEC22-HF02), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.24 |
| R1 | static | 0.00 | -0.85 |
| R1 | static_t1 | 0.00 | -0.76 |
| R1 | static_t2 | 0.00 | -0.63 |
| R1 | static_t3 | 0.00 | -0.74 |
| R1 | static_t4 | 0.00 | -0.65 |
| R1 | static_t5 | 0.00 | -0.60 |
| R1 | static_t6 | 0.00 | -0.52 |
| R1 | static_t7 | 0.00 | -0.65 |
| R1 | static_t8 | 0.00 | -0.62 |
| R1 | static_t9 | 0.00 | -0.78 |
| R2 | sched3 | 0.00 | -0.01 |
| R2 | sched3_t1 | 0.00 | -0.24 |
| R2 | sched3_t2 | 0.00 | -0.20 |
| R2 | sched3_t3 | 0.00 | -0.15 |
| R2 | sched3_t4 | 0.00 | -0.08 |
| R2 | sched3_t5 | 0.00 | -0.17 |
| R2 | sched3_t6 | 0.00 | 0.04 |
| R2 | sched3_t7 | 0.00 | -0.44 |
| R2 | sched3_t8 | 0.00 | -0.12 |
| R2 | sched3_t9 | 0.00 | -0.19 |
| R4det | ppo_g12_s3 | 0.00 | 0.15 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | 0.10 |
| R4det | ppo_g12_s4 | 0.00 | 0.19 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | 0.14 |
| R4det | ppo_g12_s5 | 0.00 | 0.23 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | 0.06 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.08 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -0.75 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -0.79 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | 0.09 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | 0.16 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | 0.07 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | 0.05 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | 0.13 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | 0.13 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.61* |
| schedule_tuned | - | +0.62* |
| schedule_replay | ppo_g12 | +0.71* / +0.79* / +0.70* |
| discovery | ppo_g12 | +0.10* / +0.17* / +0.08 |
| feedback_det | ppo_g12 | +0.06 / +0.03 / +0.16* |
| feedback_sampled | ppo_g12 | +0.05 / +0.01 / -0.07 |
| noise | ppo_g12 | -0.04 / -0.03 / +0.05 |
| policy_mean | ppo_g12 | -0.45* / -0.13* / -0.16* |
| beyond_mean | ppo_g12 | +1.23* / +0.95* / +1.01* |
| vs_bar_det | ppo_g12 | +0.16* / +0.20* / +0.24* |
| vs_bar_sampled | ppo_g12 | +0.11* / +0.15* / +0.07 |
| vs_best10_det | ppo_g12 | +0.11* / +0.16* / +0.19* |
| total_det | ppo_g12 | +1.39* / +1.43* / +1.46* |

## ues_cec22_f07_d20 (CEC22-HF10), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.54 |
| R1 | static | 0.00 | -1.22 |
| R1 | static_t1 | 0.00 | -1.04 |
| R1 | static_t2 | 0.00 | -1.28 |
| R1 | static_t3 | 0.00 | -1.10 |
| R1 | static_t4 | 0.00 | -1.18 |
| R1 | static_t5 | 0.00 | -1.01 |
| R1 | static_t6 | 0.00 | -1.16 |
| R1 | static_t7 | 0.00 | -1.34 |
| R1 | static_t8 | 0.00 | -1.23 |
| R1 | static_t9 | 0.00 | -1.15 |
| R2 | sched3 | 0.00 | -0.77 |
| R2 | sched3_t1 | 0.00 | -0.80 |
| R2 | sched3_t2 | 0.00 | -1.21 |
| R2 | sched3_t3 | 0.00 | -1.21 |
| R2 | sched3_t4 | 0.00 | -1.19 |
| R2 | sched3_t5 | 0.00 | -0.91 |
| R2 | sched3_t6 | 0.00 | -1.13 |
| R2 | sched3_t7 | 0.00 | -1.06 |
| R2 | sched3_t8 | 0.00 | -1.23 |
| R2 | sched3_t9 | 0.00 | -1.12 |
| R4det | ppo_g12_s3 | 0.00 | -1.21 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -0.93 |
| R4det | ppo_g12_s4 | 0.00 | -0.03 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -0.05 |
| R4det | ppo_g12_s5 | 0.00 | 0.08 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -0.21 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.53 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -1.56 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -1.64 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -1.22 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -0.61 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -0.17 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -0.97 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -0.09 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | 0.17 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.50* |
| schedule_tuned | - | +0.24* |
| schedule_replay | ppo_g12 | -0.18* / +0.43* / +0.87* |
| discovery | ppo_g12 | -0.42* / +0.19* / +0.64* |
| feedback_det | ppo_g12 | +0.01 / +0.58* / +0.24 |
| feedback_sampled | ppo_g12 | +0.04 / +0.04 / -0.38* |
| noise | ppo_g12 | +0.25* / +0.52* / +0.34 |
| policy_mean | ppo_g12 | -0.49* / -0.52* / -0.60* |
| beyond_mean | ppo_g12 | +0.32* / +1.52* / +1.71* |
| vs_bar_det | ppo_g12 | -0.41* / +0.77* / +0.88* |
| vs_bar_sampled | ppo_g12 | -0.13 / +0.76* / +0.60* |
| vs_best10_det | ppo_g12 | -0.41* / +0.77* / +0.88* |
| total_det | ppo_g12 | +0.32* / +1.50* / +1.61* |

## ues_cec22_f07_d20 (CEC22-HF10), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.56 |
| R1 | static | 0.00 | -1.27 |
| R1 | static_t1 | 0.00 | -1.09 |
| R1 | static_t2 | 0.00 | -1.34 |
| R1 | static_t3 | 0.00 | -1.10 |
| R1 | static_t4 | 0.00 | -1.22 |
| R1 | static_t5 | 0.00 | -1.08 |
| R1 | static_t6 | 0.00 | -1.22 |
| R1 | static_t7 | 0.00 | -1.35 |
| R1 | static_t8 | 0.00 | -1.27 |
| R1 | static_t9 | 0.00 | -1.21 |
| R2 | sched3 | 0.00 | -0.91 |
| R2 | sched3_t1 | 0.00 | -0.87 |
| R2 | sched3_t2 | 0.00 | -1.23 |
| R2 | sched3_t3 | 0.00 | -1.23 |
| R2 | sched3_t4 | 0.00 | -1.27 |
| R2 | sched3_t5 | 0.00 | -0.96 |
| R2 | sched3_t6 | 0.00 | -1.11 |
| R2 | sched3_t7 | 0.00 | -1.07 |
| R2 | sched3_t8 | 0.00 | -1.27 |
| R2 | sched3_t9 | 0.00 | -1.12 |
| R4det | ppo_g12_s3 | 0.00 | -1.16 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -0.96 |
| R4det | ppo_g12_s4 | 0.00 | -0.18 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -0.14 |
| R4det | ppo_g12_s5 | 0.00 | 0.17 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -0.00 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.55 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -1.60 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -1.69 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -1.17 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -0.77 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -0.36 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -1.09 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -0.23 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -0.32 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.47* |
| schedule_tuned | - | +0.21* |
| schedule_replay | ppo_g12 | -0.08 / +0.32* / +0.73* |
| discovery | ppo_g12 | -0.30* / +0.11 / +0.52* |
| feedback_det | ppo_g12 | +0.01 / +0.58* / +0.53* |
| feedback_sampled | ppo_g12 | +0.13 / +0.09 / +0.32* |
| noise | ppo_g12 | +0.08* / +0.54* / +0.04 |
| policy_mean | ppo_g12 | -0.46* / -0.52* / -0.60* |
| beyond_mean | ppo_g12 | +0.39* / +1.42* / +1.86* |
| vs_bar_det | ppo_g12 | -0.28* / +0.69* / +1.05* |
| vs_bar_sampled | ppo_g12 | -0.09 / +0.74* / +0.87* |
| vs_best10_det | ppo_g12 | -0.28* / +0.69* / +1.05* |
| total_det | ppo_g12 | +0.40* / +1.37* / +1.73* |

## ues_cec22_f08_d20 (CEC22-HF06), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.33 |
| R1 | static | 0.00 | -1.26 |
| R1 | static_t1 | 0.00 | -1.24 |
| R1 | static_t2 | 0.00 | -1.31 |
| R1 | static_t3 | 0.00 | -1.15 |
| R1 | static_t4 | 0.00 | -1.23 |
| R1 | static_t5 | 0.00 | -1.25 |
| R1 | static_t6 | 0.00 | -1.21 |
| R1 | static_t7 | 0.00 | -1.18 |
| R1 | static_t8 | 0.00 | -1.18 |
| R1 | static_t9 | 0.00 | -1.21 |
| R2 | sched3 | 0.00 | -1.22 |
| R2 | sched3_t1 | 0.00 | -1.03 |
| R2 | sched3_t2 | 0.00 | -1.11 |
| R2 | sched3_t3 | 0.00 | -1.32 |
| R2 | sched3_t4 | 0.00 | -1.16 |
| R2 | sched3_t5 | 0.00 | -1.23 |
| R2 | sched3_t6 | 0.00 | -0.92 |
| R2 | sched3_t7 | 0.00 | -1.32 |
| R2 | sched3_t8 | 0.00 | -1.20 |
| R2 | sched3_t9 | 0.00 | -1.21 |
| R4det | ppo_g12_s3 | 0.00 | -0.31 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -0.41 |
| R4det | ppo_g12_s4 | 0.00 | -0.44 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -0.44 |
| R4det | ppo_g12_s5 | 0.00 | -0.74 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -0.76 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.32 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -1.34 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -1.33 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -0.42 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -0.43 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -0.86 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -0.52 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -0.43 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -0.75 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.18* |
| schedule_tuned | - | +0.12 |
| schedule_replay | ppo_g12 | +0.73* / +0.72* / +0.30* |
| discovery | ppo_g12 | +0.61* / +0.60* / +0.17 |
| feedback_det | ppo_g12 | +0.11 / -0.01 / +0.11 |
| feedback_sampled | ppo_g12 | +0.12 / -0.00 / -0.01 |
| noise | ppo_g12 | -0.10 / -0.00 / +0.11 |
| policy_mean | ppo_g12 | -0.17* / -0.19* / -0.17* |
| beyond_mean | ppo_g12 | +1.01* / +0.90* / +0.58* |
| vs_bar_det | ppo_g12 | +0.72* / +0.59* / +0.29* |
| vs_bar_sampled | ppo_g12 | +0.62* / +0.60* / +0.28* |
| vs_best10_det | ppo_g12 | +0.72* / +0.59* / +0.29* |
| total_det | ppo_g12 | +1.02* / +0.89* / +0.59* |

## ues_cec22_f08_d20 (CEC22-HF06), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.36 |
| R1 | static | 0.00 | -1.20 |
| R1 | static_t1 | 0.00 | -1.17 |
| R1 | static_t2 | 0.00 | -1.22 |
| R1 | static_t3 | 0.00 | -1.17 |
| R1 | static_t4 | 0.00 | -1.19 |
| R1 | static_t5 | 0.00 | -1.20 |
| R1 | static_t6 | 0.00 | -1.13 |
| R1 | static_t7 | 0.00 | -1.26 |
| R1 | static_t8 | 0.00 | -1.17 |
| R1 | static_t9 | 0.00 | -1.22 |
| R2 | sched3 | 0.00 | -1.08 |
| R2 | sched3_t1 | 0.00 | -0.92 |
| R2 | sched3_t2 | 0.00 | -0.98 |
| R2 | sched3_t3 | 0.00 | -1.19 |
| R2 | sched3_t4 | 0.00 | -1.15 |
| R2 | sched3_t5 | 0.00 | -1.15 |
| R2 | sched3_t6 | 0.00 | -0.93 |
| R2 | sched3_t7 | 0.00 | -1.13 |
| R2 | sched3_t8 | 0.00 | -1.11 |
| R2 | sched3_t9 | 0.00 | -1.22 |
| R4det | ppo_g12_s3 | 0.00 | -0.39 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -0.31 |
| R4det | ppo_g12_s4 | 0.00 | -0.57 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -0.58 |
| R4det | ppo_g12_s5 | 0.00 | -0.79 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -0.77 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -1.32 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -1.38 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -1.33 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -0.56 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -0.56 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -0.76 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -0.60 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -0.54 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -0.76 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.20* |
| schedule_tuned | - | +0.25* |
| schedule_replay | ppo_g12 | +0.60* / +0.60* / +0.41* |
| discovery | ppo_g12 | +0.35* / +0.35* / +0.16* |
| feedback_det | ppo_g12 | +0.18* / -0.01 / -0.03 |
| feedback_sampled | ppo_g12 | +0.29* / -0.03 / -0.01 |
| noise | ppo_g12 | -0.04 / +0.02 / -0.00 |
| policy_mean | ppo_g12 | -0.15* / -0.22* / -0.16* |
| beyond_mean | ppo_g12 | +0.93* / +0.81* / +0.54* |
| vs_bar_det | ppo_g12 | +0.53* / +0.34* / +0.13 |
| vs_bar_sampled | ppo_g12 | +0.61* / +0.34* / +0.15 |
| vs_best10_det | ppo_g12 | +0.53* / +0.34* / +0.13 |
| total_det | ppo_g12 | +0.98* / +0.79* / +0.58* |

## ues_cec22_f09_d20 (CEC22-CF01), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.26 |
| R1 | static | 0.00 | -2.26 |
| R1 | static_t1 | 0.00 | -2.26 |
| R1 | static_t2 | 0.00 | -2.26 |
| R1 | static_t3 | 0.00 | -2.26 |
| R1 | static_t4 | 0.00 | -2.26 |
| R1 | static_t5 | 0.00 | -2.25 |
| R1 | static_t6 | 0.00 | -2.26 |
| R1 | static_t7 | 0.00 | -2.26 |
| R1 | static_t8 | 0.00 | -2.26 |
| R1 | static_t9 | 0.00 | -2.26 |
| R2 | sched3 | 0.00 | -2.26 |
| R2 | sched3_t1 | 0.00 | -2.26 |
| R2 | sched3_t2 | 0.00 | -2.26 |
| R2 | sched3_t3 | 0.00 | -2.26 |
| R2 | sched3_t4 | 0.00 | -2.26 |
| R2 | sched3_t5 | 0.00 | -2.26 |
| R2 | sched3_t6 | 0.00 | -2.26 |
| R2 | sched3_t7 | 0.00 | -2.26 |
| R2 | sched3_t8 | 0.00 | -2.26 |
| R2 | sched3_t9 | 0.00 | -2.26 |
| R4det | ppo_g12_s3 | 0.00 | -2.26 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -2.26 |
| R4det | ppo_g12_s4 | 0.00 | -2.26 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -2.26 |
| R4det | ppo_g12_s5 | 0.00 | -2.26 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -2.26 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -2.26 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -2.26 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -2.26 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -2.26 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -2.26 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -2.26 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -2.26 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -2.26 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -2.26 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.01 |
| schedule_tuned | - | -0.01 |
| schedule_replay | ppo_g12 | -0.01 / -0.01 / -0.01 |
| discovery | ppo_g12 | +0.00 / -0.00 / -0.00 |
| feedback_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| feedback_sampled | ppo_g12 | -0.00 / +0.00 / +0.00 |
| noise | ppo_g12 | -0.00 / -0.00 / -0.00 |
| policy_mean | ppo_g12 | -0.01 / -0.01 / -0.01 |
| beyond_mean | ppo_g12 | +0.00 / -0.00 / +0.00 |
| vs_bar_det | ppo_g12 | -0.01 / -0.01 / -0.01 |
| vs_bar_sampled | ppo_g12 | -0.01 / -0.01 / -0.01 |
| vs_best10_det | ppo_g12 | -0.01 / -0.01 / -0.01 |
| total_det | ppo_g12 | +0.00 / -0.00 / -0.00 |

## ues_cec22_f09_d20 (CEC22-CF01), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.32 |
| R1 | static | 0.00 | -2.32 |
| R1 | static_t1 | 0.00 | -2.32 |
| R1 | static_t2 | 0.00 | -2.32 |
| R1 | static_t3 | 0.00 | -2.32 |
| R1 | static_t4 | 0.00 | -2.32 |
| R1 | static_t5 | 0.00 | -2.32 |
| R1 | static_t6 | 0.00 | -2.32 |
| R1 | static_t7 | 0.00 | -2.32 |
| R1 | static_t8 | 0.00 | -2.32 |
| R1 | static_t9 | 0.00 | -2.32 |
| R2 | sched3 | 0.00 | -2.32 |
| R2 | sched3_t1 | 0.00 | -2.32 |
| R2 | sched3_t2 | 0.00 | -2.32 |
| R2 | sched3_t3 | 0.00 | -2.32 |
| R2 | sched3_t4 | 0.00 | -2.32 |
| R2 | sched3_t5 | 0.00 | -2.32 |
| R2 | sched3_t6 | 0.00 | -2.32 |
| R2 | sched3_t7 | 0.00 | -2.32 |
| R2 | sched3_t8 | 0.00 | -2.32 |
| R2 | sched3_t9 | 0.00 | -2.32 |
| R4det | ppo_g12_s3 | 0.00 | -2.32 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -2.32 |
| R4det | ppo_g12_s4 | 0.00 | -2.32 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -2.32 |
| R4det | ppo_g12_s5 | 0.00 | -2.32 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -2.32 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -2.32 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -2.32 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -2.32 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -2.32 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -2.32 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -2.32 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -2.32 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -2.32 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -2.32 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.00 |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g12 | -0.00 / -0.00 / -0.00 |
| discovery | ppo_g12 | -0.00 / -0.00 / -0.00 |
| feedback_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| feedback_sampled | ppo_g12 | -0.00 / -0.00 / +0.00 |
| noise | ppo_g12 | +0.00 / -0.00 / -0.00 |
| policy_mean | ppo_g12 | -0.00 / -0.00 / -0.00 |
| beyond_mean | ppo_g12 | +0.00 / -0.00 / +0.00 |
| vs_bar_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| vs_bar_sampled | ppo_g12 | -0.00 / -0.00 / -0.00 |
| vs_best10_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| total_det | ppo_g12 | +0.00 / -0.00 / +0.00 |

## ues_cec22_f10_d20 (CEC22-CF02), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.12 |
| R1 | static | 0.00 | -2.07 |
| R1 | static_t1 | 0.00 | -2.00 |
| R1 | static_t2 | 0.00 | -2.00 |
| R1 | static_t3 | 0.00 | -2.07 |
| R1 | static_t4 | 0.00 | -2.00 |
| R1 | static_t5 | 0.00 | -2.07 |
| R1 | static_t6 | 0.00 | -2.06 |
| R1 | static_t7 | 0.00 | -2.06 |
| R1 | static_t8 | 0.00 | -2.08 |
| R1 | static_t9 | 0.00 | -2.07 |
| R2 | sched3 | 0.00 | -2.06 |
| R2 | sched3_t1 | 0.00 | -2.00 |
| R2 | sched3_t2 | 0.00 | -2.00 |
| R2 | sched3_t3 | 0.00 | -2.07 |
| R2 | sched3_t4 | 0.00 | -2.00 |
| R2 | sched3_t5 | 0.00 | -2.07 |
| R2 | sched3_t6 | 0.00 | -2.06 |
| R2 | sched3_t7 | 0.00 | -2.07 |
| R2 | sched3_t8 | 0.00 | -2.01 |
| R2 | sched3_t9 | 0.00 | -2.01 |
| R4det | ppo_g12_s3 | 0.00 | -2.00 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -2.00 |
| R4det | ppo_g12_s4 | 0.00 | -2.00 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -2.00 |
| R4det | ppo_g12_s5 | 0.00 | -2.00 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -2.00 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -2.07 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -2.07 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -2.00 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -2.00 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -2.01 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -2.00 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -2.00 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -2.01 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -2.00 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.11* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g12 | +0.00* / -0.01* / -0.00 |
| discovery | ppo_g12 | +0.00* / -0.01* / -0.00 |
| feedback_det | ppo_g12 | +0.00 / +0.01 / +0.00* |
| feedback_sampled | ppo_g12 | +0.00 / +0.01 / +0.00 |
| noise | ppo_g12 | -0.00 / -0.01 / +0.00 |
| policy_mean | ppo_g12 | -0.07* / -0.06* / -0.00 |
| beyond_mean | ppo_g12 | +0.07* / +0.06* / +0.00* |
| vs_bar_det | ppo_g12 | +0.00* / -0.00* / +0.00 |
| vs_bar_sampled | ppo_g12 | +0.00* / -0.00* / +0.00 |
| vs_best10_det | ppo_g12 | +0.01 / +0.01 / +0.01 |
| total_det | ppo_g12 | +0.11* / +0.11* / +0.11* |

## ues_cec22_f10_d20 (CEC22-CF02), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.51 |
| R1 | static | 0.00 | -2.15 |
| R1 | static_t1 | 0.00 | -2.10 |
| R1 | static_t2 | 0.00 | -2.12 |
| R1 | static_t3 | 0.00 | -2.18 |
| R1 | static_t4 | 0.00 | -2.12 |
| R1 | static_t5 | 0.00 | -2.15 |
| R1 | static_t6 | 0.00 | -2.16 |
| R1 | static_t7 | 0.00 | -2.14 |
| R1 | static_t8 | 0.00 | -2.23 |
| R1 | static_t9 | 0.00 | -2.12 |
| R2 | sched3 | 0.00 | -2.15 |
| R2 | sched3_t1 | 0.00 | -2.10 |
| R2 | sched3_t2 | 0.00 | -2.12 |
| R2 | sched3_t3 | 0.00 | -2.14 |
| R2 | sched3_t4 | 0.00 | -2.12 |
| R2 | sched3_t5 | 0.00 | -2.15 |
| R2 | sched3_t6 | 0.00 | -2.20 |
| R2 | sched3_t7 | 0.00 | -2.12 |
| R2 | sched3_t8 | 0.00 | -2.04 |
| R2 | sched3_t9 | 0.00 | -2.11 |
| R4det | ppo_g12_s3 | 0.00 | -2.09 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -2.08 |
| R4det | ppo_g12_s4 | 0.00 | -2.12 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -2.11 |
| R4det | ppo_g12_s5 | 0.00 | -2.08 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -2.09 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -2.32 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -2.16 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -2.11 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -2.09 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -2.12 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -2.10 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -2.09 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -2.12 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -2.08 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.40* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g12 | +0.02 / -0.00 / +0.02 |
| discovery | ppo_g12 | +0.02 / -0.00 / +0.02 |
| feedback_det | ppo_g12 | -0.00 / -0.00 / +0.02 |
| feedback_sampled | ppo_g12 | +0.01 / +0.01 / -0.01 |
| noise | ppo_g12 | +0.00 / -0.00 / +0.01 |
| policy_mean | ppo_g12 | -0.20* / -0.04* / +0.00 |
| beyond_mean | ppo_g12 | +0.23* / +0.03* / +0.03* |
| vs_bar_det | ppo_g12 | +0.02 / -0.01 / +0.03* |
| vs_bar_sampled | ppo_g12 | +0.04* / +0.00 / +0.02 |
| vs_best10_det | ppo_g12 | -0.05 / -0.08* / -0.04 |
| total_det | ppo_g12 | +0.42* / +0.39* / +0.43* |

## ues_cec22_f11_d20 (CEC22-CF06), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.05 | -2.01 |
| R1 | static | 0.05 | -2.00 |
| R1 | static_t1 | 0.02 | -2.05 |
| R1 | static_t2 | 0.05 | -1.96 |
| R1 | static_t3 | 0.05 | -1.96 |
| R1 | static_t4 | 0.05 | -2.01 |
| R1 | static_t5 | 0.03 | -1.83 |
| R1 | static_t6 | 0.00 | -2.02 |
| R1 | static_t7 | 0.08 | -1.47 |
| R1 | static_t8 | 0.05 | -2.01 |
| R1 | static_t9 | 0.05 | -2.01 |
| R2 | sched3 | 0.07 | -1.82 |
| R2 | sched3_t1 | 0.03 | -1.99 |
| R2 | sched3_t2 | 0.07 | -1.69 |
| R2 | sched3_t3 | 0.05 | -1.97 |
| R2 | sched3_t4 | 0.13 | -1.12 |
| R2 | sched3_t5 | 0.08 | -1.65 |
| R2 | sched3_t6 | 0.00 | -1.84 |
| R2 | sched3_t7 | 0.08 | -1.49 |
| R2 | sched3_t8 | 0.05 | -2.01 |
| R2 | sched3_t9 | 0.05 | -1.98 |
| R4det | ppo_g12_s3 | 0.05 | -1.95 |
| R4sampled | ppo_g12_s3_stoch | 0.07 | -1.78 |
| R4det | ppo_g12_s4 | 0.05 | -2.01 |
| R4sampled | ppo_g12_s4_stoch | 0.07 | -1.83 |
| R4det | ppo_g12_s5 | 0.10 | -1.32 |
| R4sampled | ppo_g12_s5_stoch | 0.10 | -1.14 |
| R1p | rpmean_ppo_g12_s3 | 0.05 | -1.96 |
| R1p | rpmean_ppo_g12_s4 | 0.05 | -2.01 |
| R1p | rpmean_ppo_g12_s5 | 0.12 | -1.21 |
| R3a | rpmed_ppo_g12_s3 | 0.05 | -1.81 |
| R3a | rpmed_ppo_g12_s4 | 0.07 | -1.83 |
| R3a | rpmed_ppo_g12_s5 | 0.05 | -1.55 |
| R3b | rpyoke_ppo_g12_s3 | 0.07 | -1.78 |
| R3b | rpyoke_ppo_g12_s4 | 0.08 | -1.66 |
| R3b | rpyoke_ppo_g12_s5 | 0.05 | -1.60 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.05* |
| schedule_tuned | - | +0.31 |
| schedule_replay | ppo_g12 | +0.15* / +0.13 / +0.41* |
| discovery | ppo_g12 | -0.16 / -0.18 / +0.10 |
| feedback_det | ppo_g12 | -0.14 / -0.17 / +0.24 |
| feedback_sampled | ppo_g12 | +0.00 / -0.17 / +0.46 |
| noise | ppo_g12 | +0.03 / +0.18 / -0.04 |
| policy_mean | ppo_g12 | +0.00 / -0.05* / +0.75* |
| beyond_mean | ppo_g12 | +0.00 / +0.00 / -0.11 |
| vs_bar_det | ppo_g12 | -0.30 / -0.36* / +0.34 |
| vs_bar_sampled | ppo_g12 | -0.12 / -0.18 / +0.52 |
| vs_best10_det | ppo_g12 | -0.47* / -0.52* / +0.17 |
| total_det | ppo_g12 | +0.06* / +0.00 / +0.69* |

## ues_cec22_f11_d20 (CEC22-CF06), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.26 | 0.18 |
| R1 | static | 0.26 | 0.35 |
| R1 | static_t1 | 0.26 | 0.69 |
| R1 | static_t2 | 0.29 | 0.79 |
| R1 | static_t3 | 0.27 | 0.38 |
| R1 | static_t4 | 0.30 | 0.61 |
| R1 | static_t5 | 0.28 | 0.70 |
| R1 | static_t6 | 0.22 | 0.64 |
| R1 | static_t7 | 0.36 | 1.29 |
| R1 | static_t8 | 0.26 | 0.18 |
| R1 | static_t9 | 0.26 | 0.20 |
| R2 | sched3 | 0.33 | 0.95 |
| R2 | sched3_t1 | 0.25 | 0.53 |
| R2 | sched3_t2 | 0.35 | 1.48 |
| R2 | sched3_t3 | 0.30 | 0.64 |
| R2 | sched3_t4 | 0.38 | 1.48 |
| R2 | sched3_t5 | 0.37 | 1.37 |
| R2 | sched3_t6 | 0.32 | 1.14 |
| R2 | sched3_t7 | 0.41 | 1.81 |
| R2 | sched3_t8 | 0.27 | 0.28 |
| R2 | sched3_t9 | 0.27 | 0.33 |
| R4det | ppo_g12_s3 | 0.34 | 1.20 |
| R4sampled | ppo_g12_s3_stoch | 0.34 | 1.18 |
| R4det | ppo_g12_s4 | 0.26 | 0.18 |
| R4sampled | ppo_g12_s4_stoch | 0.28 | 0.48 |
| R4det | ppo_g12_s5 | 0.32 | 1.10 |
| R4sampled | ppo_g12_s5_stoch | 0.39 | 1.63 |
| R1p | rpmean_ppo_g12_s3 | 0.33 | 1.07 |
| R1p | rpmean_ppo_g12_s4 | 0.26 | 0.18 |
| R1p | rpmean_ppo_g12_s5 | 0.33 | 1.23 |
| R3a | rpmed_ppo_g12_s3 | 0.37 | 1.50 |
| R3a | rpmed_ppo_g12_s4 | 0.28 | 0.40 |
| R3a | rpmed_ppo_g12_s5 | 0.29 | 1.85 |
| R3b | rpyoke_ppo_g12_s3 | 0.35 | 1.31 |
| R3b | rpyoke_ppo_g12_s4 | 0.27 | 0.29 |
| R3b | rpyoke_ppo_g12_s5 | 0.32 | 1.32 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.62* |
| schedule_tuned | - | +0.58* |
| schedule_replay | ppo_g12 | +0.71* / -0.40* / +1.06* |
| discovery | ppo_g12 | +0.13 / -0.97* / +0.48 |
| feedback_det | ppo_g12 | -0.30 / -0.21 / -0.75* |
| feedback_sampled | ppo_g12 | -0.13 / +0.18 / +0.31 |
| noise | ppo_g12 | -0.19 / -0.10 / -0.53* |
| policy_mean | ppo_g12 | +0.28* / -0.61* / +0.44 |
| beyond_mean | ppo_g12 | +0.13 / +0.00 / -0.13 |
| vs_bar_det | ppo_g12 | -0.17 / -1.18* / -0.27 |
| vs_bar_sampled | ppo_g12 | -0.19 / -0.89* / +0.26 |
| vs_best10_det | ppo_g12 | -0.61* / -1.63* / -0.72 |
| total_det | ppo_g12 | +1.02* / +0.01* / +0.92* |

## ues_cec22_f12_d20 (CEC22-CF07), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.41 |
| R1 | static | 0.00 | -2.37 |
| R1 | static_t1 | 0.00 | -2.38 |
| R1 | static_t2 | 0.00 | -2.38 |
| R1 | static_t3 | 0.00 | -2.38 |
| R1 | static_t4 | 0.00 | -2.38 |
| R1 | static_t5 | 0.00 | -2.37 |
| R1 | static_t6 | 0.00 | -2.38 |
| R1 | static_t7 | 0.00 | -2.38 |
| R1 | static_t8 | 0.00 | -2.38 |
| R1 | static_t9 | 0.00 | -2.38 |
| R2 | sched3 | 0.00 | -2.38 |
| R2 | sched3_t1 | 0.00 | -2.38 |
| R2 | sched3_t2 | 0.00 | -2.38 |
| R2 | sched3_t3 | 0.00 | -2.38 |
| R2 | sched3_t4 | 0.00 | -2.38 |
| R2 | sched3_t5 | 0.00 | -2.37 |
| R2 | sched3_t6 | 0.00 | -2.38 |
| R2 | sched3_t7 | 0.00 | -2.38 |
| R2 | sched3_t8 | 0.00 | -2.38 |
| R2 | sched3_t9 | 0.00 | -2.38 |
| R4det | ppo_g12_s3 | 0.00 | -2.37 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -2.37 |
| R4det | ppo_g12_s4 | 0.00 | -2.37 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -2.37 |
| R4det | ppo_g12_s5 | 0.00 | -2.37 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -2.38 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -2.38 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -2.38 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -2.39 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -2.37 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -2.37 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -2.37 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -2.37 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -2.37 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -2.37 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.03* |
| schedule_tuned | - | -0.00 |
| schedule_replay | ppo_g12 | +0.00 / -0.00 / +0.00 |
| discovery | ppo_g12 | +0.00* / -0.00 / +0.00 |
| feedback_det | ppo_g12 | -0.00 / +0.00 / -0.00 |
| feedback_sampled | ppo_g12 | +0.00 / -0.00* / -0.00 |
| noise | ppo_g12 | -0.00 / +0.00* / -0.00 |
| policy_mean | ppo_g12 | -0.00* / -0.01* / -0.02* |
| beyond_mean | ppo_g12 | +0.00* / +0.01* / +0.02* |
| vs_bar_det | ppo_g12 | +0.00 / -0.00 / +0.00 |
| vs_bar_sampled | ppo_g12 | +0.00 / -0.00 / -0.00 |
| vs_best10_det | ppo_g12 | +0.00 / -0.00 / +0.00 |
| total_det | ppo_g12 | +0.04* / +0.03* / +0.04* |

## ues_cec22_f12_d20 (CEC22-CF07), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.42 |
| R1 | static | 0.00 | -2.39 |
| R1 | static_t1 | 0.00 | -2.39 |
| R1 | static_t2 | 0.00 | -2.39 |
| R1 | static_t3 | 0.00 | -2.39 |
| R1 | static_t4 | 0.00 | -2.39 |
| R1 | static_t5 | 0.00 | -2.39 |
| R1 | static_t6 | 0.00 | -2.39 |
| R1 | static_t7 | 0.00 | -2.39 |
| R1 | static_t8 | 0.00 | -2.39 |
| R1 | static_t9 | 0.00 | -2.39 |
| R2 | sched3 | 0.00 | -2.39 |
| R2 | sched3_t1 | 0.00 | -2.39 |
| R2 | sched3_t2 | 0.00 | -2.39 |
| R2 | sched3_t3 | 0.00 | -2.39 |
| R2 | sched3_t4 | 0.00 | -2.39 |
| R2 | sched3_t5 | 0.00 | -2.38 |
| R2 | sched3_t6 | 0.00 | -2.40 |
| R2 | sched3_t7 | 0.00 | -2.39 |
| R2 | sched3_t8 | 0.00 | -2.39 |
| R2 | sched3_t9 | 0.00 | -2.39 |
| R4det | ppo_g12_s3 | 0.00 | -2.38 |
| R4sampled | ppo_g12_s3_stoch | 0.00 | -2.39 |
| R4det | ppo_g12_s4 | 0.00 | -2.39 |
| R4sampled | ppo_g12_s4_stoch | 0.00 | -2.39 |
| R4det | ppo_g12_s5 | 0.00 | -2.39 |
| R4sampled | ppo_g12_s5_stoch | 0.00 | -2.39 |
| R1p | rpmean_ppo_g12_s3 | 0.00 | -2.40 |
| R1p | rpmean_ppo_g12_s4 | 0.00 | -2.40 |
| R1p | rpmean_ppo_g12_s5 | 0.00 | -2.41 |
| R3a | rpmed_ppo_g12_s3 | 0.00 | -2.38 |
| R3a | rpmed_ppo_g12_s4 | 0.00 | -2.38 |
| R3a | rpmed_ppo_g12_s5 | 0.00 | -2.39 |
| R3b | rpyoke_ppo_g12_s3 | 0.00 | -2.39 |
| R3b | rpyoke_ppo_g12_s4 | 0.00 | -2.38 |
| R3b | rpyoke_ppo_g12_s5 | 0.00 | -2.39 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.03* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g12 | +0.00 / +0.00 / -0.00 |
| discovery | ppo_g12 | -0.00 / -0.00 / -0.00 |
| feedback_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| feedback_sampled | ppo_g12 | +0.00 / -0.00 / +0.00 |
| noise | ppo_g12 | -0.00 / +0.00 / -0.00 |
| policy_mean | ppo_g12 | -0.01* / -0.02* / -0.02* |
| beyond_mean | ppo_g12 | +0.01* / +0.02* / +0.02* |
| vs_bar_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| vs_bar_sampled | ppo_g12 | -0.00 / +0.00 / -0.00 |
| vs_best10_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| total_det | ppo_g12 | +0.03* / +0.03* / +0.03* |

## bipop_f15_d20 (RastriginRotated), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.11 | 0.78 |
| R1 | static | 0.01 | 3.84 |
| R1 | static_t1 | 0.02 | 4.72 |
| R1 | static_t2 | 0.25 | 2.27 |
| R1 | static_t3 | 0.37 | 3.40 |
| R1 | static_t4 | 0.58 | 5.06 |
| R1 | static_t5 | 0.22 | 2.96 |
| R1 | static_t6 | 0.25 | 3.21 |
| R1 | static_t7 | 0.28 | 3.79 |
| R1 | static_t8 | 0.18 | 2.84 |
| R1 | static_t9 | 0.39 | 4.32 |
| R2 | sched3 | 0.98 | 7.84 |
| R2 | sched3_t1 | 0.81 | 6.47 |
| R2 | sched3_t2 | 0.95 | 7.60 |
| R2 | sched3_t3 | 0.91 | 7.28 |
| R2 | sched3_t4 | 0.83 | 6.63 |
| R2 | sched3_t5 | 0.88 | 7.37 |
| R2 | sched3_t6 | 0.90 | 7.20 |
| R2 | sched3_t7 | 0.90 | 7.19 |
| R2 | sched3_t8 | 0.85 | 6.80 |
| R2 | sched3_t9 | 0.86 | 6.88 |
| R4det | ppo_res_e10_s3_tf | 0.54 | 6.82 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.68 | 7.06 |
| R4det | ppo_res_e10_s4_tf | 0.47 | 6.74 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.36 | 6.22 |
| R4det | ppo_res_e10_s5_tf | 0.40 | 6.18 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.39 | 5.88 |
| R4det | ppo_res_lstm_s3_tf | 0.83 | 6.74 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.85 | 7.01 |
| R4det | ppo_res_lstm_s4_tf | 0.97 | 7.76 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.91 | 7.55 |
| R4det | ppo_res_lstm_s5_tf | 0.95 | 7.67 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.89 | 7.34 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 2.26 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.28 | 2.16 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.01 | 3.21 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.54 | 4.32 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 2.69 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.24 | 2.21 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.32 | 3.04 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.67 | 5.66 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.26 | 5.01 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.80 | 6.47 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.89 | 7.20 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.91 | 7.28 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.38 | 4.26 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.40 | 4.93 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.13 | 3.39 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.73 | 6.23 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.78 | 6.90 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.77 | 6.57 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.94* |
| schedule_tuned | - | +2.87* |
| schedule_replay | ppo_res_e10 | -1.68* / +0.94 / +0.29 |
| schedule_replay | ppo_res_lstm | +1.75* / +2.48* / +2.55* |
| discovery | ppo_res_e10 | -4.56* / -1.94* / -2.58* |
| discovery | ppo_res_lstm | -1.13* / -0.40 / -0.32 |
| feedback_det | ppo_res_e10 | +3.78* / +1.08* / +1.17* |
| feedback_det | ppo_res_lstm | +0.28 / +0.56* / +0.40 |
| feedback_sampled | ppo_res_e10 | +2.80* / +1.29* / +2.49* |
| feedback_sampled | ppo_res_lstm | +0.78 / +0.65* / +0.77* |
| noise | ppo_res_e10 | +1.22* / -0.73 / -1.62* |
| noise | ppo_res_lstm | -0.24 / -0.30 / -0.71 |
| policy_mean | ppo_res_e10 | -2.47* / -2.56* / -1.52* |
| policy_mean | ppo_res_lstm | -0.40 / -2.03* / -2.51* |
| beyond_mean | ppo_res_e10 | +4.56* / +4.58* / +2.98* |
| beyond_mean | ppo_res_lstm | +2.42* / +5.06* / +5.46* |
| vs_bar_det | ppo_res_e10 | -0.78* / -0.86* / -1.42* |
| vs_bar_det | ppo_res_lstm | -0.85* / +0.16 / +0.08 |
| vs_bar_sampled | ppo_res_e10 | -0.54 / -1.38* / -1.71* |
| vs_bar_sampled | ppo_res_lstm | -0.59* / -0.05 / -0.25 |
| vs_best10_det | ppo_res_e10 | -0.78* / -0.86* / -1.42* |
| vs_best10_det | ppo_res_lstm | -0.85* / +0.16 / +0.08 |
| total_det | ppo_res_e10 | +6.04* / +5.96* / +5.40* |
| total_det | ppo_res_lstm | +5.97* / +6.98* / +6.89* |

## bipop_f16_d20 (Weierstrass), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.19 | 3.09 |
| R1 | static | 0.71 | 6.73 |
| R1 | static_t1 | 0.58 | 5.95 |
| R1 | static_t2 | 0.81 | 6.97 |
| R1 | static_t3 | 0.66 | 7.04 |
| R1 | static_t4 | 0.68 | 6.53 |
| R1 | static_t5 | 0.62 | 6.56 |
| R1 | static_t6 | 0.33 | 6.07 |
| R1 | static_t7 | 0.57 | 5.90 |
| R1 | static_t8 | 0.78 | 6.77 |
| R1 | static_t9 | 0.66 | 6.32 |
| R2 | sched3 | 0.55 | 5.87 |
| R2 | sched3_t1 | 0.51 | 6.45 |
| R2 | sched3_t2 | 0.79 | 6.97 |
| R2 | sched3_t3 | 0.66 | 7.04 |
| R2 | sched3_t4 | 0.74 | 6.76 |
| R2 | sched3_t5 | 0.51 | 6.00 |
| R2 | sched3_t6 | 0.65 | 6.07 |
| R2 | sched3_t7 | 0.73 | 6.63 |
| R2 | sched3_t8 | 0.67 | 6.17 |
| R2 | sched3_t9 | 0.67 | 6.32 |
| R4det | ppo_res_e10_s3_tf | 0.83 | 7.21 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.87 | 7.47 |
| R4det | ppo_res_e10_s4_tf | 0.79 | 7.00 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.83 | 7.17 |
| R4det | ppo_res_e10_s5_tf | 0.90 | 7.61 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.88 | 7.42 |
| R4det | ppo_res_lstm_s3_tf | 0.86 | 7.30 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.86 | 7.34 |
| R4det | ppo_res_lstm_s4_tf | 0.86 | 7.38 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.74 | 6.95 |
| R4det | ppo_res_lstm_s5_tf | 0.72 | 6.83 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.79 | 7.33 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.60 | 5.76 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.65 | 6.43 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.64 | 6.41 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.67 | 6.50 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.69 | 6.74 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.64 | 6.34 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.81 | 7.05 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.69 | 6.53 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.67 | 6.72 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.67 | 6.28 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.75 | 6.84 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.66 | 6.32 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.75 | 6.86 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.65 | 6.54 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.78 | 7.11 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.71 | 6.59 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.72 | 6.74 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.76 | 6.99 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.95* |
| schedule_tuned | - | -0.06 |
| schedule_replay | ppo_res_e10 | +0.02 / -0.50 / -0.31 |
| schedule_replay | ppo_res_lstm | -0.75* / -0.20 / -0.72* |
| discovery | ppo_res_e10 | +0.08 / -0.44 / -0.25 |
| discovery | ppo_res_lstm | -0.69* / -0.14 / -0.66* |
| feedback_det | ppo_res_e10 | +0.16 / +0.47 / +0.89* |
| feedback_det | ppo_res_lstm | +1.01* / +0.54* / +0.51 |
| feedback_sampled | ppo_res_e10 | +0.61* / +0.63 / +0.31 |
| feedback_sampled | ppo_res_lstm | +0.75* / +0.21 / +0.34 |
| noise | ppo_res_e10 | -0.19 / +0.01 / +0.39 |
| noise | ppo_res_lstm | +0.31 / -0.10 / +0.67* |
| policy_mean | ppo_res_e10 | -1.27* / -0.60 / -0.62* |
| policy_mean | ppo_res_lstm | -0.54 / -0.30 / -0.69 |
| beyond_mean | ppo_res_e10 | +1.45* / +0.57 / +1.20* |
| beyond_mean | ppo_res_lstm | +0.80* / +0.64* / +0.49 |
| vs_bar_det | ppo_res_e10 | +0.24 / +0.03 / +0.64* |
| vs_bar_det | ppo_res_lstm | +0.32 / +0.40 / -0.15 |
| vs_bar_sampled | ppo_res_e10 | +0.49 / +0.20 / +0.45 |
| vs_bar_sampled | ppo_res_lstm | +0.36 / -0.03 / +0.35 |
| vs_best10_det | ppo_res_e10 | +0.45 / +0.24 / +0.85* |
| vs_best10_det | ppo_res_lstm | +0.53* / +0.61* / +0.07 |
| total_det | ppo_res_e10 | +4.12* / +3.92* / +4.53* |
| total_det | ppo_res_lstm | +4.21* / +4.29* / +3.74* |

## bipop_f18_d20 (Schaffers1000), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.37 | 5.49 |
| R1 | static | 0.90 | 7.63 |
| R1 | static_t1 | 0.90 | 7.87 |
| R1 | static_t2 | 0.96 | 7.85 |
| R1 | static_t3 | 0.98 | 7.98 |
| R1 | static_t4 | 0.89 | 7.65 |
| R1 | static_t5 | 0.98 | 7.97 |
| R1 | static_t6 | 0.79 | 7.50 |
| R1 | static_t7 | 0.93 | 7.71 |
| R1 | static_t8 | 0.89 | 7.63 |
| R1 | static_t9 | 0.84 | 7.36 |
| R2 | sched3 | 1.00 | 8.00 |
| R2 | sched3_t1 | 0.97 | 8.00 |
| R2 | sched3_t2 | 0.95 | 7.83 |
| R2 | sched3_t3 | 0.98 | 7.92 |
| R2 | sched3_t4 | 0.90 | 7.79 |
| R2 | sched3_t5 | 0.90 | 7.64 |
| R2 | sched3_t6 | 0.90 | 7.64 |
| R2 | sched3_t7 | 0.92 | 7.74 |
| R2 | sched3_t8 | 0.96 | 7.92 |
| R2 | sched3_t9 | 0.95 | 7.80 |
| R4det | ppo_res_e10_s3_tf | 1.00 | 8.00 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 1.00 | 8.00 |
| R4det | ppo_res_e10_s4_tf | 0.97 | 7.92 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.99 | 7.99 |
| R4det | ppo_res_e10_s5_tf | 1.00 | 8.00 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.99 | 7.99 |
| R4det | ppo_res_lstm_s3_tf | 0.99 | 7.97 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.98 | 7.94 |
| R4det | ppo_res_lstm_s4_tf | 0.97 | 7.91 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.99 | 7.97 |
| R4det | ppo_res_lstm_s5_tf | 0.98 | 7.95 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.98 | 7.98 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.92 | 7.78 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.90 | 7.69 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.95 | 7.83 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.92 | 7.73 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.40 | 7.82 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.97 | 7.88 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.87 | 7.59 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.87 | 7.58 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.98 | 7.94 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.99 | 7.98 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.86 | 7.48 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.98 | 7.92 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.87 | 7.72 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.88 | 7.65 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.96 | 7.86 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.86 | 7.64 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.82 | 7.43 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.94 | 7.85 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.38* |
| schedule_tuned | - | +0.13* |
| schedule_replay | ppo_res_e10 | -0.28* / -0.29* / +0.07 |
| schedule_replay | ppo_res_lstm | +0.11* / -0.39* / +0.05 |
| discovery | ppo_res_e10 | -0.41* / -0.42* / -0.06 |
| discovery | ppo_res_lstm | -0.02 / -0.52* / -0.08 |
| feedback_det | ppo_res_e10 | +0.41* / +0.34* / +0.06 |
| feedback_det | ppo_res_lstm | -0.01 / +0.43* / +0.02 |
| feedback_sampled | ppo_res_e10 | +0.28* / +0.34* / +0.13* |
| feedback_sampled | ppo_res_lstm | +0.30* / +0.55* / +0.13* |
| noise | ppo_res_e10 | +0.12 / +0.07 / -0.08 |
| noise | ppo_res_lstm | -0.35* / -0.05 / -0.07 |
| policy_mean | ppo_res_e10 | -0.09 / -0.18 / -0.04 |
| policy_mean | ppo_res_lstm | -0.14 / -0.05 / +0.01 |
| beyond_mean | ppo_res_e10 | +0.22* / +0.23* / +0.17* |
| beyond_mean | ppo_res_lstm | +0.24* / +0.09 / +0.06 |
| vs_bar_det | ppo_res_e10 | +0.00 / -0.08 / +0.00 |
| vs_bar_det | ppo_res_lstm | -0.03 / -0.09 / -0.05 |
| vs_bar_sampled | ppo_res_e10 | +0.00 / -0.01 / -0.01 |
| vs_bar_sampled | ppo_res_lstm | -0.06 / -0.03 / -0.02 |
| vs_best10_det | ppo_res_e10 | +0.03 / -0.04 / +0.03 |
| vs_best10_det | ppo_res_lstm | +0.00 / -0.06 / -0.02 |
| total_det | ppo_res_e10 | +2.51* / +2.43* / +2.51* |
| total_det | ppo_res_lstm | +2.48* / +2.42* / +2.46* |

## bipop_f19_d20 (GriewankRosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.39 |
| R1 | static | 0.00 | 0.79 |
| R1 | static_t1 | 0.00 | 0.68 |
| R1 | static_t2 | 0.00 | 0.87 |
| R1 | static_t3 | 0.00 | 0.74 |
| R1 | static_t4 | 0.00 | 0.88 |
| R1 | static_t5 | 0.00 | 0.81 |
| R1 | static_t6 | 0.00 | 0.82 |
| R1 | static_t7 | 0.00 | 0.81 |
| R1 | static_t8 | 0.00 | 0.78 |
| R1 | static_t9 | 0.00 | 0.84 |
| R2 | sched3 | 0.00 | 1.02 |
| R2 | sched3_t1 | 0.00 | 0.95 |
| R2 | sched3_t2 | 0.00 | 0.87 |
| R2 | sched3_t3 | 0.00 | 1.01 |
| R2 | sched3_t4 | 0.00 | 0.96 |
| R2 | sched3_t5 | 0.00 | 0.87 |
| R2 | sched3_t6 | 0.00 | 0.90 |
| R2 | sched3_t7 | 0.00 | 0.73 |
| R2 | sched3_t8 | 0.00 | 1.00 |
| R2 | sched3_t9 | 0.00 | 0.84 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.91 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.89 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.92 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.92 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.96 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.96 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 1.06 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 1.00 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.95 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.94 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 1.01 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.96 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.86 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.92 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.99 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.91 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.93 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.72 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.84 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.98 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.95 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.88 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 1.00 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.93 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.94 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.94 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.91 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.98 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.89 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.48* |
| schedule_tuned | - | +0.15* |
| schedule_replay | ppo_res_e10 | -0.03 / +0.11* / +0.09* |
| schedule_replay | ppo_res_lstm | +0.01 / +0.13* / +0.06 |
| discovery | ppo_res_e10 | -0.18* / -0.04 / -0.06 |
| discovery | ppo_res_lstm | -0.14* / -0.02 / -0.09 |
| feedback_det | ppo_res_e10 | +0.08* / -0.06 / +0.01 |
| feedback_det | ppo_res_lstm | +0.18* / -0.05 / +0.08 |
| feedback_sampled | ppo_res_e10 | +0.00 / -0.02 / +0.02 |
| feedback_sampled | ppo_res_lstm | +0.10 / -0.05 / +0.06 |
| noise | ppo_res_e10 | +0.06 / -0.05 / -0.01 |
| noise | ppo_res_lstm | +0.03 / -0.02 / -0.03 |
| policy_mean | ppo_res_e10 | -0.01 / +0.05 / +0.12* |
| policy_mean | ppo_res_lstm | +0.04 / +0.06 / -0.15* |
| beyond_mean | ppo_res_e10 | +0.05 / +0.00 / -0.03 |
| beyond_mean | ppo_res_lstm | +0.15* / +0.02 / +0.28* |
| vs_bar_det | ppo_res_e10 | -0.11* / -0.10* / -0.06 |
| vs_bar_det | ppo_res_lstm | +0.04 / -0.07 / -0.01 |
| vs_bar_sampled | ppo_res_e10 | -0.13* / -0.10* / -0.06 |
| vs_bar_sampled | ppo_res_lstm | -0.02 / -0.08 / -0.06 |
| vs_best10_det | ppo_res_e10 | -0.11* / -0.10* / -0.06 |
| vs_best10_det | ppo_res_lstm | +0.04 / -0.07 / -0.01 |
| total_det | ppo_res_e10 | +0.52* / +0.53* / +0.57* |
| total_det | ppo_res_lstm | +0.67* / +0.56* / +0.62* |

## bipop_f20_d20 (Schwefel), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.10 |
| R1 | static | 0.00 | -0.00 |
| R1 | static_t1 | 0.00 | -0.07 |
| R1 | static_t2 | 0.00 | -0.03 |
| R1 | static_t3 | 0.00 | 0.06 |
| R1 | static_t4 | 0.00 | -0.02 |
| R1 | static_t5 | 0.00 | -0.03 |
| R1 | static_t6 | 0.00 | -0.03 |
| R1 | static_t7 | 0.00 | -0.04 |
| R1 | static_t8 | 0.00 | 0.04 |
| R1 | static_t9 | 0.00 | -0.04 |
| R2 | sched3 | 0.00 | 0.11 |
| R2 | sched3_t1 | 0.00 | 0.18 |
| R2 | sched3_t2 | 0.00 | 0.11 |
| R2 | sched3_t3 | 0.00 | 0.11 |
| R2 | sched3_t4 | 0.00 | 0.00 |
| R2 | sched3_t5 | 0.00 | 0.16 |
| R2 | sched3_t6 | 0.00 | 0.03 |
| R2 | sched3_t7 | 0.00 | 0.17 |
| R2 | sched3_t8 | 0.00 | 0.21 |
| R2 | sched3_t9 | 0.00 | 0.13 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.28 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.40 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.35 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.37 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.28 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.25 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.39 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.28 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.26 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.25 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.06 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.13 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.12 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.01 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.12 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.02 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.02 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.01 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.03 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.02 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.06 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.04 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.07 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.04 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.04 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.05 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.01 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.02 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.16* |
| schedule_tuned | - | +0.12* |
| schedule_replay | ppo_res_e10 | -0.08* / -0.06* / -0.09* |
| schedule_replay | ppo_res_lstm | -0.05* / +0.00 / -0.02 |
| discovery | ppo_res_e10 | -0.20* / -0.17* / -0.21* |
| discovery | ppo_res_lstm | -0.16* / -0.11* / -0.14* |
| feedback_det | ppo_res_e10 | +0.36* / +0.39* / +0.39* |
| feedback_det | ppo_res_lstm | +0.33* / +0.33* / +0.22* |
| feedback_sampled | ppo_res_e10 | +0.35* / +0.39* / +0.32* |
| feedback_sampled | ppo_res_lstm | +0.30* / +0.30* / +0.23* |
| noise | ppo_res_e10 | -0.05* / -0.05* / -0.01 |
| noise | ppo_res_lstm | -0.07* / -0.07* / -0.02 |
| policy_mean | ppo_res_e10 | -0.12* / -0.19* / -0.18* |
| policy_mean | ppo_res_lstm | -0.07* / -0.18* / -0.08* |
| beyond_mean | ppo_res_e10 | +0.40* / +0.53* / +0.49* |
| beyond_mean | ppo_res_lstm | +0.35* / +0.51* / +0.28* |
| vs_bar_det | ppo_res_e10 | +0.16* / +0.22* / +0.19* |
| vs_bar_det | ppo_res_lstm | +0.17* / +0.22* / +0.08* |
| vs_bar_sampled | ppo_res_e10 | +0.10* / +0.17* / +0.10* |
| vs_bar_sampled | ppo_res_lstm | +0.07* / +0.11* / +0.07* |
| vs_best10_det | ppo_res_e10 | +0.16* / +0.22* / +0.19* |
| vs_best10_det | ppo_res_lstm | +0.17* / +0.22* / +0.08* |
| total_det | ppo_res_e10 | +0.44* / +0.50* / +0.47* |
| total_det | ppo_res_lstm | +0.44* / +0.49* / +0.36* |

## bipop_f21_d20 (Gallagher101), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.65 | 5.21 |
| R1 | static | 0.80 | 6.41 |
| R1 | static_t1 | 0.82 | 6.59 |
| R1 | static_t2 | 0.81 | 6.50 |
| R1 | static_t3 | 0.74 | 5.92 |
| R1 | static_t4 | 0.73 | 5.84 |
| R1 | static_t5 | 0.78 | 6.23 |
| R1 | static_t6 | 0.77 | 6.19 |
| R1 | static_t7 | 0.73 | 5.84 |
| R1 | static_t8 | 0.89 | 7.13 |
| R1 | static_t9 | 0.75 | 6.01 |
| R2 | sched3 | 0.73 | 5.86 |
| R2 | sched3_t1 | 0.83 | 6.66 |
| R2 | sched3_t2 | 0.79 | 6.32 |
| R2 | sched3_t3 | 0.75 | 6.04 |
| R2 | sched3_t4 | 0.73 | 5.84 |
| R2 | sched3_t5 | 0.78 | 6.23 |
| R2 | sched3_t6 | 0.76 | 6.09 |
| R2 | sched3_t7 | 0.76 | 6.08 |
| R2 | sched3_t8 | 0.78 | 6.24 |
| R2 | sched3_t9 | 0.83 | 6.64 |
| R4det | ppo_res_e10_s3_tf | 0.89 | 7.13 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.88 | 7.05 |
| R4det | ppo_res_e10_s4_tf | 0.84 | 6.72 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.83 | 6.65 |
| R4det | ppo_res_e10_s5_tf | 0.85 | 6.80 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.74 | 6.08 |
| R4det | ppo_res_lstm_s3_tf | 0.81 | 6.49 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.85 | 6.88 |
| R4det | ppo_res_lstm_s4_tf | 0.87 | 6.97 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.77 | 6.17 |
| R4det | ppo_res_lstm_s5_tf | 0.84 | 6.73 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.84 | 6.73 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.81 | 6.49 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.86 | 6.92 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.79 | 6.31 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.81 | 6.49 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.87 | 6.95 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.83 | 6.65 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.87 | 6.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.86 | 6.88 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.87 | 7.00 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.84 | 6.72 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.86 | 6.94 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.85 | 6.79 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.77 | 6.17 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.75 | 5.99 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.77 | 6.16 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.78 | 6.24 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.80 | 6.40 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.83 | 6.64 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.29* |
| schedule_tuned | - | +0.17 |
| schedule_replay | ppo_res_e10 | +0.47 / +0.39 / +0.50 |
| schedule_replay | ppo_res_lstm | +0.22 / +0.44 / +0.30 |
| discovery | ppo_res_e10 | +0.30 / +0.22 / +0.33 |
| discovery | ppo_res_lstm | +0.05 / +0.27 / +0.13 |
| feedback_det | ppo_res_e10 | +0.16 / -0.17 / -0.20 |
| feedback_det | ppo_res_lstm | -0.22 / +0.03 / -0.07 |
| feedback_sampled | ppo_res_e10 | +0.88* / +0.66 / -0.08 |
| feedback_sampled | ppo_res_lstm | +0.64 / -0.23 / +0.08 |
| noise | ppo_res_e10 | -0.79* / -0.89* / -0.84* |
| noise | ppo_res_lstm | -0.48 / -0.54 / -0.15 |
| policy_mean | ppo_res_e10 | -0.01 / +0.42 / -0.18 |
| policy_mean | ppo_res_lstm | -0.01 / +0.46 / +0.15 |
| beyond_mean | ppo_res_e10 | +0.64* / -0.20 / +0.49 |
| beyond_mean | ppo_res_lstm | +0.00 / +0.02 / +0.08 |
| vs_bar_det | ppo_res_e10 | +0.47 / +0.05 / +0.13 |
| vs_bar_det | ppo_res_lstm | -0.17 / +0.31 / +0.06 |
| vs_bar_sampled | ppo_res_e10 | +0.39 / -0.02 / -0.58 |
| vs_bar_sampled | ppo_res_lstm | +0.22 / -0.49 / +0.06 |
| vs_best10_det | ppo_res_e10 | +0.94* / +0.53 / +0.61 |
| vs_best10_det | ppo_res_lstm | +0.30 / +0.78* / +0.54 |
| total_det | ppo_res_e10 | +1.92* / +1.51* / +1.59* |
| total_det | ppo_res_lstm | +1.28* / +1.76* / +1.52* |

## bipop_f22_d20 (Gallagher21), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.12 | 0.85 |
| R1 | static | 0.23 | 1.87 |
| R1 | static_t1 | 0.20 | 1.68 |
| R1 | static_t2 | 0.29 | 2.61 |
| R1 | static_t3 | 0.25 | 1.99 |
| R1 | static_t4 | 0.30 | 2.42 |
| R1 | static_t5 | 0.24 | 1.88 |
| R1 | static_t6 | 0.25 | 1.98 |
| R1 | static_t7 | 0.25 | 2.72 |
| R1 | static_t8 | 0.26 | 2.03 |
| R1 | static_t9 | 0.22 | 1.71 |
| R2 | sched3 | 0.27 | 2.16 |
| R2 | sched3_t1 | 0.24 | 1.84 |
| R2 | sched3_t2 | 0.29 | 2.61 |
| R2 | sched3_t3 | 0.24 | 1.88 |
| R2 | sched3_t4 | 0.27 | 2.16 |
| R2 | sched3_t5 | 0.19 | 2.39 |
| R2 | sched3_t6 | 0.16 | 1.30 |
| R2 | sched3_t7 | 0.30 | 2.75 |
| R2 | sched3_t8 | 0.25 | 2.02 |
| R2 | sched3_t9 | 0.17 | 1.31 |
| R4det | ppo_res_e10_s3_tf | 0.30 | 2.46 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.33 | 2.79 |
| R4det | ppo_res_e10_s4_tf | 0.13 | 2.20 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.13 | 1.73 |
| R4det | ppo_res_e10_s5_tf | 0.26 | 2.05 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.29 | 2.31 |
| R4det | ppo_res_lstm_s3_tf | 0.22 | 3.20 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.21 | 2.98 |
| R4det | ppo_res_lstm_s4_tf | 0.23 | 2.18 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.23 | 2.35 |
| R4det | ppo_res_lstm_s5_tf | 0.35 | 2.92 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.21 | 1.76 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.19 | 1.89 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.27 | 2.14 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.30 | 2.35 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.18 | 2.72 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.21 | 1.63 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.29 | 2.28 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.17 | 2.34 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.31 | 2.55 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.30 | 2.38 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.16 | 2.54 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.18 | 1.56 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.21 | 1.82 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.27 | 2.59 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.32 | 2.98 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.23 | 1.90 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.22 | 2.64 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.17 | 1.55 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.18 | 1.68 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.76* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | -0.27 / -0.06 / -0.23 |
| schedule_replay | ppo_res_lstm | -0.07 / -1.05* / -0.79* |
| discovery | ppo_res_e10 | -0.27 / -0.06 / -0.23 |
| discovery | ppo_res_lstm | -0.07 / -1.05* / -0.79 |
| feedback_det | ppo_res_e10 | +0.12 / -0.34 / -0.33 |
| feedback_det | ppo_res_lstm | +0.66 / +0.62 / +1.10* |
| feedback_sampled | ppo_res_e10 | +0.20 / -1.24* / +0.42 |
| feedback_sampled | ppo_res_lstm | +0.34 / +0.80 / +0.08 |
| noise | ppo_res_e10 | +0.25 / +0.43 / -0.48 |
| noise | ppo_res_lstm | +0.10 / -0.01 / -0.14 |
| policy_mean | ppo_res_e10 | -0.72 / -0.47 / -0.26 |
| policy_mean | ppo_res_lstm | +0.11 / -0.98* / -0.33 |
| beyond_mean | ppo_res_e10 | +0.56 / +0.06 / -0.30 |
| beyond_mean | ppo_res_lstm | +0.48 / +0.55 / +0.64 |
| vs_bar_det | ppo_res_e10 | -0.15 / -0.41 / -0.56 |
| vs_bar_det | ppo_res_lstm | +0.59 / -0.43 / +0.31 |
| vs_bar_sampled | ppo_res_e10 | +0.18 / -0.88 / -0.30 |
| vs_bar_sampled | ppo_res_lstm | +0.37 / -0.26 / -0.85* |
| vs_best10_det | ppo_res_e10 | +0.58 / +0.32 / +0.17 |
| vs_best10_det | ppo_res_lstm | +1.32* / +0.30 / +1.04 |
| total_det | ppo_res_e10 | +1.61* / +1.35* / +1.20* |
| total_det | ppo_res_lstm | +2.35* / +1.33* / +2.07* |

## bipop_f23_d20 (Katsuura), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.01 | 1.88 |
| R1 | static | 0.02 | 2.23 |
| R1 | static_t1 | 0.01 | 2.04 |
| R1 | static_t2 | 0.04 | 2.08 |
| R1 | static_t3 | 0.00 | 2.27 |
| R1 | static_t4 | 0.01 | 2.09 |
| R1 | static_t5 | 0.06 | 2.57 |
| R1 | static_t6 | 0.02 | 2.02 |
| R1 | static_t7 | 0.05 | 2.34 |
| R1 | static_t8 | 0.05 | 2.20 |
| R1 | static_t9 | 0.02 | 2.16 |
| R2 | sched3 | 0.19 | 3.41 |
| R2 | sched3_t1 | 0.21 | 3.58 |
| R2 | sched3_t2 | 0.16 | 3.31 |
| R2 | sched3_t3 | 0.03 | 2.89 |
| R2 | sched3_t4 | 0.04 | 2.34 |
| R2 | sched3_t5 | 0.15 | 3.09 |
| R2 | sched3_t6 | 0.22 | 3.75 |
| R2 | sched3_t7 | 0.14 | 2.91 |
| R2 | sched3_t8 | 0.16 | 2.97 |
| R2 | sched3_t9 | 0.05 | 2.30 |
| R4det | ppo_res_e10_s3_tf | 0.31 | 4.19 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.16 | 3.45 |
| R4det | ppo_res_e10_s4_tf | 0.24 | 4.05 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.15 | 3.22 |
| R4det | ppo_res_e10_s5_tf | 0.27 | 4.28 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.28 | 4.17 |
| R4det | ppo_res_lstm_s3_tf | 0.21 | 3.54 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.14 | 3.11 |
| R4det | ppo_res_lstm_s4_tf | 0.14 | 3.14 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.06 | 2.71 |
| R4det | ppo_res_lstm_s5_tf | 0.19 | 3.57 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.16 | 3.58 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.04 | 2.36 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.06 | 2.67 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.05 | 2.46 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.02 | 2.23 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.05 | 2.55 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.03 | 2.37 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.03 | 2.34 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.03 | 2.23 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.05 | 2.64 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.08 | 2.65 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.10 | 2.81 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.11 | 2.85 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.09 | 2.61 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.11 | 2.56 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.11 | 2.81 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.09 | 2.74 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.04 | 2.42 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.06 | 2.54 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.17 |
| schedule_tuned | - | +1.26* |
| schedule_replay | ppo_res_e10 | +0.30* / +0.18 / +0.59* |
| schedule_replay | ppo_res_lstm | +0.61* / +0.77* / +0.80* |
| discovery | ppo_res_e10 | -0.97* / -1.08* / -0.67 |
| discovery | ppo_res_lstm | -0.66 / -0.50 / -0.46 |
| feedback_det | ppo_res_e10 | +1.85* / +1.82* / +1.64* |
| feedback_det | ppo_res_lstm | +0.89* / +0.33 / +0.72* |
| feedback_sampled | ppo_res_e10 | +0.84* / +0.66* / +1.36* |
| feedback_sampled | ppo_res_lstm | +0.36 / +0.29 / +1.04* |
| noise | ppo_res_e10 | +0.27 / +0.33 / +0.17 |
| noise | ppo_res_lstm | +0.09 / -0.40 / -0.31 |
| policy_mean | ppo_res_e10 | +0.32* / +0.62* / +0.41* |
| policy_mean | ppo_res_lstm | +0.19* / +0.51* / +0.33* |
| beyond_mean | ppo_res_e10 | +1.83* / +1.39* / +1.82* |
| beyond_mean | ppo_res_lstm | +1.31* / +0.59* / +1.20* |
| vs_bar_det | ppo_res_e10 | +0.88* / +0.74* / +0.97* |
| vs_bar_det | ppo_res_lstm | +0.23 / -0.17 / +0.26 |
| vs_bar_sampled | ppo_res_e10 | +0.14 / -0.08 / +0.86* |
| vs_bar_sampled | ppo_res_lstm | -0.20 / -0.60* / +0.27 |
| vs_best10_det | ppo_res_e10 | +0.88* / +0.74* / +0.97* |
| vs_best10_det | ppo_res_lstm | +0.23 / -0.17 / +0.26 |
| total_det | ppo_res_e10 | +2.31* / +2.18* / +2.40* |
| total_det | ppo_res_lstm | +1.66* / +1.26* / +1.70* |

## bipop_f24_d20 (LunacekBiRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.25 |
| R1 | static | 0.00 | -0.90 |
| R1 | static_t1 | 0.00 | -1.04 |
| R1 | static_t2 | 0.00 | -0.98 |
| R1 | static_t3 | 0.00 | -0.96 |
| R1 | static_t4 | 0.00 | -0.92 |
| R1 | static_t5 | 0.00 | -0.98 |
| R1 | static_t6 | 0.00 | -0.95 |
| R1 | static_t7 | 0.00 | -0.99 |
| R1 | static_t8 | 0.00 | -0.88 |
| R1 | static_t9 | 0.00 | -0.98 |
| R2 | sched3 | 0.00 | -0.94 |
| R2 | sched3_t1 | 0.00 | -0.94 |
| R2 | sched3_t2 | 0.00 | -0.88 |
| R2 | sched3_t3 | 0.00 | -0.96 |
| R2 | sched3_t4 | 0.00 | -0.92 |
| R2 | sched3_t5 | 0.00 | -0.99 |
| R2 | sched3_t6 | 0.00 | -0.91 |
| R2 | sched3_t7 | 0.00 | -0.94 |
| R2 | sched3_t8 | 0.00 | -0.93 |
| R2 | sched3_t9 | 0.00 | -0.90 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -0.85 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | -0.85 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -0.85 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -0.90 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.84 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -0.85 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | -0.86 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -0.82 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -0.84 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | -0.91 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | -0.85 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | -0.91 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.92 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.91 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.93 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.90 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.90 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.92 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.86 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.86 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.88 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.83 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.88 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.88 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.93 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.85 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.90 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.87 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.92 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.95 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.34* |
| schedule_tuned | - | +0.02 |
| schedule_replay | ppo_res_e10 | +0.04 / +0.05 / +0.02 |
| schedule_replay | ppo_res_lstm | +0.07* / +0.02 / +0.03 |
| discovery | ppo_res_e10 | +0.02 / +0.03 / -0.00 |
| discovery | ppo_res_lstm | +0.05 / +0.00 / +0.00 |
| feedback_det | ppo_res_e10 | +0.02 / +0.01 / +0.04 |
| feedback_det | ppo_res_lstm | -0.03 / +0.04 / +0.03 |
| feedback_sampled | ppo_res_e10 | +0.07 / -0.04 / +0.06 |
| feedback_sampled | ppo_res_lstm | +0.05 / +0.01 / +0.04 |
| noise | ppo_res_e10 | -0.06 / +0.00 / -0.02 |
| noise | ppo_res_lstm | -0.05 / -0.04 / -0.07 |
| policy_mean | ppo_res_e10 | -0.02 / -0.01 / -0.03 |
| policy_mean | ppo_res_lstm | +0.00 / +0.00 / -0.02 |
| beyond_mean | ppo_res_e10 | +0.07 / +0.07 / +0.09 |
| beyond_mean | ppo_res_lstm | +0.04 / +0.06 / +0.08* |
| vs_bar_det | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| vs_bar_det | ppo_res_lstm | +0.02 / +0.05 / +0.03 |
| vs_bar_sampled | ppo_res_e10 | +0.03 / -0.02 / +0.04 |
| vs_bar_sampled | ppo_res_lstm | +0.06 / -0.03 / -0.03 |
| vs_best10_det | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| vs_best10_det | ppo_res_lstm | +0.02 / +0.05 / +0.03 |
| total_det | ppo_res_e10 | +0.40* / +0.40* / +0.41* |
| total_det | ppo_res_lstm | +0.39* / +0.41* / +0.40* |

## bipop_cec22_f04_d20 (CEC22-StepRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.05 | 0.07 |
| R1 | static | 0.03 | 1.40 |
| R1 | static_t1 | 0.10 | 0.77 |
| R1 | static_t2 | 0.07 | 0.29 |
| R1 | static_t3 | 0.12 | 0.81 |
| R1 | static_t4 | 0.00 | 1.20 |
| R1 | static_t5 | 0.10 | 0.74 |
| R1 | static_t6 | 0.18 | 1.45 |
| R1 | static_t7 | 0.17 | 1.22 |
| R1 | static_t8 | 0.03 | 0.17 |
| R1 | static_t9 | 0.00 | 1.17 |
| R2 | sched3 | 0.45 | 5.24 |
| R2 | sched3_t1 | 0.48 | 3.99 |
| R2 | sched3_t2 | 0.53 | 4.37 |
| R2 | sched3_t3 | 0.52 | 4.08 |
| R2 | sched3_t4 | 0.65 | 5.18 |
| R2 | sched3_t5 | 0.33 | 3.25 |
| R2 | sched3_t6 | 0.23 | 1.84 |
| R2 | sched3_t7 | 0.43 | 3.42 |
| R2 | sched3_t8 | 0.55 | 4.37 |
| R2 | sched3_t9 | 0.58 | 4.65 |
| R4det | ppo_res_e10_s3_tf | 0.17 | 1.68 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.13 | 1.44 |
| R4det | ppo_res_e10_s4_tf | 0.08 | 1.09 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.12 | 1.71 |
| R4det | ppo_res_e10_s5_tf | 0.08 | 1.12 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.15 | 2.01 |
| R4det | ppo_res_lstm_s3_tf | 0.37 | 3.00 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.35 | 2.74 |
| R4det | ppo_res_lstm_s4_tf | 0.45 | 3.69 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.35 | 3.18 |
| R4det | ppo_res_lstm_s5_tf | 0.28 | 3.06 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.35 | 3.18 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.10 | 0.58 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.10 | 0.53 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.15 | 0.98 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.15 | 1.25 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.15 | 1.00 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.03 | -0.03 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.12 | 0.87 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.12 | 0.72 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.10 | 1.16 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.25 | 1.89 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.38 | 3.31 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.38 | 4.02 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.13 | 1.14 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.13 | 0.86 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.23 | 1.81 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.30 | 2.42 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.32 | 2.82 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.28 | 2.60 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.70 |
| schedule_tuned | - | +4.47* |
| schedule_replay | ppo_res_e10 | +0.10 / -0.05 / +0.39 |
| schedule_replay | ppo_res_lstm | +1.12 / +2.54* / +3.25* |
| discovery | ppo_res_e10 | -4.37* / -4.52* / -4.08* |
| discovery | ppo_res_lstm | -3.35* / -1.93* / -1.21 |
| feedback_det | ppo_res_e10 | +0.81 / +0.37 / -0.04 |
| feedback_det | ppo_res_lstm | +1.11 / +0.38 / -0.97 |
| feedback_sampled | ppo_res_e10 | +0.31 / +0.85 / +0.20 |
| feedback_sampled | ppo_res_lstm | +0.32 / +0.36 / +0.58 |
| noise | ppo_res_e10 | +0.27 / +0.14 / +0.65 |
| noise | ppo_res_lstm | +0.53 / -0.49 / -1.43* |
| policy_mean | ppo_res_e10 | -0.19 / -0.24 / +0.21 |
| policy_mean | ppo_res_lstm | +0.48 / +0.23 / -0.80* |
| beyond_mean | ppo_res_e10 | +1.10* / +0.55 / +0.15 |
| beyond_mean | ppo_res_lstm | +1.75* / +2.69* / +3.09* |
| vs_bar_det | ppo_res_e10 | -3.56* / -4.15* / -4.12* |
| vs_bar_det | ppo_res_lstm | -2.24* / -1.55* / -2.18* |
| vs_bar_sampled | ppo_res_e10 | -3.80* / -3.52* / -3.23* |
| vs_bar_sampled | ppo_res_lstm | -2.50* / -2.06* / -2.06* |
| vs_best10_det | ppo_res_e10 | -3.56* / -4.15* / -4.12* |
| vs_best10_det | ppo_res_lstm | -2.24* / -1.55* / -2.18* |
| total_det | ppo_res_e10 | +1.60* / +1.02* / +1.05* |
| total_det | ppo_res_lstm | +2.93* / +3.62* / +2.99* |

## bipop_cec22_f04_d20 (CEC22-StepRastrigin), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.04 | 0.07 |
| R1 | static | 0.09 | 1.10 |
| R1 | static_t1 | 0.15 | 1.04 |
| R1 | static_t2 | 0.14 | 0.89 |
| R1 | static_t3 | 0.12 | 0.86 |
| R1 | static_t4 | 0.00 | 2.12 |
| R1 | static_t5 | 0.14 | 1.20 |
| R1 | static_t6 | 0.32 | 2.71 |
| R1 | static_t7 | 0.17 | 1.14 |
| R1 | static_t8 | 0.12 | 0.74 |
| R1 | static_t9 | 0.00 | 1.65 |
| R2 | sched3 | 0.58 | 5.39 |
| R2 | sched3_t1 | 0.49 | 4.13 |
| R2 | sched3_t2 | 0.59 | 5.00 |
| R2 | sched3_t3 | 0.35 | 2.74 |
| R2 | sched3_t4 | 0.69 | 5.58 |
| R2 | sched3_t5 | 0.45 | 4.70 |
| R2 | sched3_t6 | 0.33 | 2.75 |
| R2 | sched3_t7 | 0.57 | 4.52 |
| R2 | sched3_t8 | 0.63 | 5.02 |
| R2 | sched3_t9 | 0.67 | 5.34 |
| R4det | ppo_res_e10_s3_tf | 0.19 | 2.05 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.19 | 2.17 |
| R4det | ppo_res_e10_s4_tf | 0.11 | 1.69 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.15 | 2.11 |
| R4det | ppo_res_e10_s5_tf | 0.15 | 1.78 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.11 | 1.13 |
| R4det | ppo_res_lstm_s3_tf | 0.49 | 3.88 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.36 | 2.83 |
| R4det | ppo_res_lstm_s4_tf | 0.34 | 3.32 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.41 | 3.53 |
| R4det | ppo_res_lstm_s5_tf | 0.37 | 3.63 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.37 | 3.30 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.13 | 0.85 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.08 | 0.36 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.15 | 0.99 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.14 | 1.02 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.27 | 2.05 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.13 | 0.79 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.18 | 1.63 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.07 | 0.29 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.07 | 0.73 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.39 | 3.06 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.47 | 4.09 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.47 | 4.37 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.09 | 0.80 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.14 | 1.06 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.22 | 2.00 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.37 | 3.11 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.35 | 3.27 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.38 | 3.50 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.97* |
| schedule_tuned | - | +4.35* |
| schedule_replay | ppo_res_e10 | +0.59 / -0.76* / -0.31 |
| schedule_replay | ppo_res_lstm | +2.01* / +3.05* / +3.33* |
| discovery | ppo_res_e10 | -3.76* / -5.11* / -4.67* |
| discovery | ppo_res_lstm | -2.34* / -1.30* / -1.03 |
| feedback_det | ppo_res_e10 | +0.42 / +1.40* / +1.05* |
| feedback_det | ppo_res_lstm | +0.82 / -0.77 / -0.74 |
| feedback_sampled | ppo_res_e10 | +1.37* / +1.05* / -0.87* |
| feedback_sampled | ppo_res_lstm | -0.28 / +0.26 / -0.20 |
| noise | ppo_res_e10 | -0.83* / +0.78* / +1.27* |
| noise | ppo_res_lstm | +0.06 / -0.82 / -0.87 |
| policy_mean | ppo_res_e10 | -0.19 / -0.68 / -0.05 |
| policy_mean | ppo_res_lstm | -0.02 / +1.00* / -0.25 |
| beyond_mean | ppo_res_e10 | +1.20* / +1.33* / +0.79 |
| beyond_mean | ppo_res_lstm | +2.86* / +1.27* / +2.84* |
| vs_bar_det | ppo_res_e10 | -3.34* / -3.71* / -3.62* |
| vs_bar_det | ppo_res_lstm | -1.52* / -2.08* / -1.76* |
| vs_bar_sampled | ppo_res_e10 | -3.23* / -3.29* / -4.27* |
| vs_bar_sampled | ppo_res_lstm | -2.56* / -1.86* / -2.09* |
| vs_best10_det | ppo_res_e10 | -3.34* / -3.71* / -3.62* |
| vs_best10_det | ppo_res_lstm | -1.52* / -2.08* / -1.76* |
| total_det | ppo_res_e10 | +1.99* / +1.62* / +1.71* |
| total_det | ppo_res_lstm | +3.81* / +3.25* / +3.57* |

## bipop_cec22_f11_d20 (CEC22-CF06), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.52 | 2.94 |
| R1 | static | 0.80 | 5.90 |
| R1 | static_t1 | 0.80 | 5.90 |
| R1 | static_t2 | 0.05 | 6.93 |
| R1 | static_t3 | 0.58 | 6.47 |
| R1 | static_t4 | 0.78 | 5.88 |
| R1 | static_t5 | 0.63 | 6.35 |
| R1 | static_t6 | 0.82 | 6.60 |
| R1 | static_t7 | 0.70 | 7.05 |
| R1 | static_t8 | 0.53 | 3.11 |
| R1 | static_t9 | 0.80 | 5.90 |
| R2 | sched3 | 0.72 | 6.31 |
| R2 | sched3_t1 | 0.83 | 6.25 |
| R2 | sched3_t2 | 0.92 | 7.13 |
| R2 | sched3_t3 | 0.83 | 7.06 |
| R2 | sched3_t4 | 0.82 | 6.20 |
| R2 | sched3_t5 | 0.87 | 7.09 |
| R2 | sched3_t6 | 0.80 | 7.10 |
| R2 | sched3_t7 | 0.88 | 7.46 |
| R2 | sched3_t8 | 0.87 | 6.78 |
| R2 | sched3_t9 | 0.73 | 6.81 |
| R4det | ppo_res_e10_s3_tf | 0.68 | 6.93 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.68 | 6.18 |
| R4det | ppo_res_e10_s4_tf | 0.85 | 7.20 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.82 | 7.04 |
| R4det | ppo_res_e10_s5_tf | 0.75 | 6.23 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.82 | 7.01 |
| R4det | ppo_res_lstm_s3_tf | 0.75 | 7.01 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.82 | 7.49 |
| R4det | ppo_res_lstm_s4_tf | 0.87 | 7.43 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.78 | 6.86 |
| R4det | ppo_res_lstm_s5_tf | 0.87 | 7.23 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.85 | 7.06 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.87 | 6.65 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.83 | 6.77 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.90 | 6.95 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.85 | 6.47 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.78 | 5.73 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.82 | 6.08 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.80 | 6.69 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.83 | 7.07 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.85 | 7.11 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.87 | 7.09 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.77 | 6.50 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.85 | 6.43 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.87 | 6.93 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.73 | 5.98 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.75 | 6.48 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.77 | 6.22 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.68 | 6.10 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.88 | 7.27 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.99* |
| schedule_tuned | - | -0.61 |
| schedule_replay | ppo_res_e10 | -0.23 / +0.15 / +0.19 |
| schedule_replay | ppo_res_lstm | +0.17 / -0.43 / -0.50 |
| discovery | ppo_res_e10 | +0.38 / +0.76 / +0.80 |
| discovery | ppo_res_lstm | +0.78 / +0.18 / +0.12 |
| feedback_det | ppo_res_e10 | +0.24 / +0.13 / -0.89 |
| feedback_det | ppo_res_lstm | -0.08 / +0.93 / +0.81 |
| feedback_sampled | ppo_res_e10 | -0.75 / +1.06 / +0.53 |
| feedback_sampled | ppo_res_lstm | +1.27* / +0.75 / -0.21 |
| noise | ppo_res_e10 | +0.24 / -1.09 / -0.64 |
| noise | ppo_res_lstm | -0.87 / -0.39 / +0.84 |
| policy_mean | ppo_res_e10 | -0.27 / -0.15 / +0.03 |
| policy_mean | ppo_res_lstm | -0.46 / -1.20* / -0.85 |
| beyond_mean | ppo_res_e10 | +0.28 / +0.43 / -0.73 |
| beyond_mean | ppo_res_lstm | +0.54 / +1.70* / +1.15 |
| vs_bar_det | ppo_res_e10 | +0.62 / +0.88 / -0.09 |
| vs_bar_det | ppo_res_lstm | +0.69 / +1.11* / +0.92 |
| vs_bar_sampled | ppo_res_e10 | -0.13 / +0.73 / +0.69 |
| vs_bar_sampled | ppo_res_lstm | +1.17* / +0.55 / +0.75 |
| vs_best10_det | ppo_res_e10 | +0.73 / +1.00 / +0.02 |
| vs_best10_det | ppo_res_lstm | +0.81 / +1.22* / +1.03 |
| total_det | ppo_res_e10 | +4.00* / +4.26* / +3.29* |
| total_det | ppo_res_lstm | +4.07* / +4.49* / +4.30* |

## bipop_cec22_f11_d20 (CEC22-CF06), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.60 | 3.81 |
| R1 | static | 0.75 | 5.46 |
| R1 | static_t1 | 0.67 | 4.54 |
| R1 | static_t2 | 0.27 | 5.51 |
| R1 | static_t3 | 0.51 | 5.29 |
| R1 | static_t4 | 0.76 | 5.49 |
| R1 | static_t5 | 0.57 | 4.83 |
| R1 | static_t6 | 0.74 | 5.38 |
| R1 | static_t7 | 0.61 | 5.98 |
| R1 | static_t8 | 0.65 | 4.39 |
| R1 | static_t9 | 0.70 | 4.86 |
| R2 | sched3 | 0.66 | 5.66 |
| R2 | sched3_t1 | 0.73 | 5.26 |
| R2 | sched3_t2 | 0.79 | 5.80 |
| R2 | sched3_t3 | 0.63 | 5.34 |
| R2 | sched3_t4 | 0.77 | 5.59 |
| R2 | sched3_t5 | 0.70 | 5.28 |
| R2 | sched3_t6 | 0.76 | 5.88 |
| R2 | sched3_t7 | 0.67 | 5.57 |
| R2 | sched3_t8 | 0.74 | 5.53 |
| R2 | sched3_t9 | 0.68 | 5.57 |
| R4det | ppo_res_e10_s3_tf | 0.65 | 5.25 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.69 | 5.48 |
| R4det | ppo_res_e10_s4_tf | 0.78 | 6.38 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.72 | 6.22 |
| R4det | ppo_res_e10_s5_tf | 0.71 | 5.64 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.60 | 5.12 |
| R4det | ppo_res_lstm_s3_tf | 0.70 | 5.97 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.63 | 5.43 |
| R4det | ppo_res_lstm_s4_tf | 0.75 | 5.78 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.72 | 5.35 |
| R4det | ppo_res_lstm_s5_tf | 0.67 | 5.35 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.73 | 5.68 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.73 | 5.17 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.70 | 5.68 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.69 | 4.75 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.74 | 5.31 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.63 | 4.12 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.77 | 5.59 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.76 | 5.68 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.71 | 5.54 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.73 | 5.65 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.74 | 5.87 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.68 | 5.53 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.69 | 4.93 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.70 | 5.51 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.68 | 5.34 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.71 | 5.44 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.65 | 5.21 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.65 | 4.62 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.65 | 5.30 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.70* |
| schedule_tuned | - | +0.15 |
| schedule_replay | ppo_res_e10 | +0.16 / +0.03 / +0.14 |
| schedule_replay | ppo_res_lstm | +0.36 / +0.02 / -0.58 |
| discovery | ppo_res_e10 | +0.01 / -0.12 / -0.01 |
| discovery | ppo_res_lstm | +0.21 / -0.13 / -0.73 |
| feedback_det | ppo_res_e10 | -0.43 / +0.83* / -0.02 |
| feedback_det | ppo_res_lstm | +0.10 / +0.25 / +0.42 |
| feedback_sampled | ppo_res_e10 | -0.03 / +0.88 / -0.31 |
| feedback_sampled | ppo_res_lstm | +0.22 / +0.73 / +0.38 |
| noise | ppo_res_e10 | -0.17 / -0.20 / -0.22 |
| noise | ppo_res_lstm | -0.66 / -0.91 / +0.37 |
| policy_mean | ppo_res_e10 | -0.34 / +0.17 / -0.76 |
| policy_mean | ppo_res_lstm | -0.20 / -1.39* / +0.08 |
| beyond_mean | ppo_res_e10 | +0.08 / +0.69 / +0.89 |
| beyond_mean | ppo_res_lstm | +0.65 / +1.65* / -0.24 |
| vs_bar_det | ppo_res_e10 | -0.42 / +0.71* / -0.03 |
| vs_bar_det | ppo_res_lstm | +0.30 / +0.11 / -0.31 |
| vs_bar_sampled | ppo_res_e10 | -0.18 / +0.56 / -0.54 |
| vs_bar_sampled | ppo_res_lstm | -0.23 / -0.32 / +0.01 |
| vs_best10_det | ppo_res_e10 | -0.34 / +0.79 / +0.05 |
| vs_best10_det | ppo_res_lstm | +0.38 / +0.19 / -0.24 |
| total_det | ppo_res_e10 | +1.44* / +2.57* / +1.83* |
| total_det | ppo_res_lstm | +2.16* / +1.97* / +1.54* |

## bipopa_f15_d20 (RastriginRotated), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.57 |
| R1 | static | 0.21 | 2.30 |
| R1 | static_t1 | 0.00 | 2.20 |
| R1 | static_t2 | 0.26 | 2.04 |
| R1 | static_t3 | 0.22 | 1.62 |
| R1 | static_t4 | 0.15 | 3.34 |
| R1 | static_t5 | 0.00 | 2.00 |
| R1 | static_t6 | 0.31 | 3.18 |
| R1 | static_t7 | 0.22 | 2.40 |
| R1 | static_t8 | 0.00 | 2.28 |
| R1 | static_t9 | 0.00 | 1.70 |
| R2 | sched3 | 0.65 | 5.17 |
| R2 | sched3_t1 | 0.90 | 7.20 |
| R2 | sched3_t2 | 0.54 | 4.50 |
| R2 | sched3_t3 | 0.94 | 7.52 |
| R2 | sched3_t4 | 0.89 | 7.12 |
| R2 | sched3_t5 | 0.35 | 3.63 |
| R2 | sched3_t6 | 0.79 | 6.31 |
| R2 | sched3_t7 | 0.93 | 7.44 |
| R2 | sched3_t8 | 0.96 | 7.68 |
| R2 | sched3_t9 | 0.98 | 7.84 |
| R4det | ppo_res_e10_s3_tf | 0.49 | 5.63 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.43 | 4.78 |
| R4det | ppo_res_e10_s4_tf | 0.57 | 5.18 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.53 | 5.15 |
| R4det | ppo_res_e10_s5_tf | 0.61 | 5.81 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.43 | 4.67 |
| R4det | ppo_res_lstm_s3_tf | 0.58 | 4.62 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.56 | 4.57 |
| R4det | ppo_res_lstm_s4_tf | 0.65 | 5.44 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.66 | 5.68 |
| R4det | ppo_res_lstm_s5_tf | 0.51 | 4.40 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.47 | 4.40 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.05 | 0.08 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.16 | 1.11 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.39 | 3.01 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.09 | 1.46 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.30 | 2.28 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.22 | 1.57 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.09 | 1.47 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.21 | 1.79 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.50 | 4.34 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.30 | 2.28 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.70 | 5.58 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.40 | 3.09 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.30 | 3.42 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.33 | 3.34 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.30 | 3.53 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.42 | 3.98 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.67 | 5.68 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.34 | 2.82 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.86* |
| schedule_tuned | - | +5.22* |
| schedule_replay | ppo_res_e10 | -0.83 / -0.51 / +2.05* |
| schedule_replay | ppo_res_lstm | -0.01 / +3.28* / +0.80 |
| discovery | ppo_res_e10 | -6.05* / -5.73* / -3.18* |
| discovery | ppo_res_lstm | -5.24* / -1.94* / -4.43* |
| feedback_det | ppo_res_e10 | +4.16* / +3.39* / +1.46* |
| feedback_det | ppo_res_lstm | +2.34* / -0.14 / +1.31* |
| feedback_sampled | ppo_res_e10 | +1.36* / +1.82* / +1.15* |
| feedback_sampled | ppo_res_lstm | +0.59 / +0.00 / +1.58* |
| noise | ppo_res_e10 | +1.95* / +1.55* / -0.81 |
| noise | ppo_res_lstm | +1.69* / +0.10 / -0.27 |
| policy_mean | ppo_res_e10 | -2.22* / -1.19* / +0.72 |
| policy_mean | ppo_res_lstm | -0.83 / -0.01 / -0.73 |
| beyond_mean | ppo_res_e10 | +5.56* / +4.07* / +2.80* |
| beyond_mean | ppo_res_lstm | +3.16* / +3.16* / +2.83* |
| vs_bar_det | ppo_res_e10 | -1.89* / -2.34* / -1.71* |
| vs_bar_det | ppo_res_lstm | -2.90* / -2.08* / -3.12* |
| vs_bar_sampled | ppo_res_e10 | -2.74* / -2.37* / -2.85* |
| vs_bar_sampled | ppo_res_lstm | -2.95* / -1.84* / -3.12* |
| vs_best10_det | ppo_res_e10 | -1.81* / -2.26* / -1.63* |
| vs_best10_det | ppo_res_lstm | -2.82* / -2.00* / -3.04* |
| total_det | ppo_res_e10 | +6.20* / +5.75* / +6.38* |
| total_det | ppo_res_lstm | +5.19* / +6.01* / +4.97* |

## bipopa_f16_d20 (Weierstrass), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.34 | 3.89 |
| R1 | static | 0.66 | 6.06 |
| R1 | static_t1 | 0.75 | 6.61 |
| R1 | static_t2 | 0.69 | 6.37 |
| R1 | static_t3 | 0.69 | 6.78 |
| R1 | static_t4 | 0.61 | 5.82 |
| R1 | static_t5 | 0.05 | 5.62 |
| R1 | static_t6 | 0.70 | 6.42 |
| R1 | static_t7 | 0.63 | 5.91 |
| R1 | static_t8 | 0.71 | 6.40 |
| R1 | static_t9 | 0.71 | 6.59 |
| R2 | sched3 | 0.79 | 6.95 |
| R2 | sched3_t1 | 0.74 | 6.70 |
| R2 | sched3_t2 | 0.81 | 7.06 |
| R2 | sched3_t3 | 0.76 | 6.71 |
| R2 | sched3_t4 | 0.70 | 6.48 |
| R2 | sched3_t5 | 0.77 | 7.05 |
| R2 | sched3_t6 | 0.77 | 6.81 |
| R2 | sched3_t7 | 0.70 | 6.40 |
| R2 | sched3_t8 | 0.63 | 6.54 |
| R2 | sched3_t9 | 0.86 | 7.30 |
| R4det | ppo_res_e10_s3_tf | 0.85 | 7.35 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.69 | 6.96 |
| R4det | ppo_res_e10_s4_tf | 0.65 | 7.32 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.72 | 7.33 |
| R4det | ppo_res_e10_s5_tf | 0.85 | 7.33 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.85 | 7.62 |
| R4det | ppo_res_lstm_s3_tf | 0.89 | 7.42 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.76 | 7.11 |
| R4det | ppo_res_lstm_s4_tf | 0.87 | 7.28 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.74 | 6.79 |
| R4det | ppo_res_lstm_s5_tf | 0.75 | 6.70 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.72 | 6.76 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.54 | 6.16 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.65 | 6.10 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.54 | 6.05 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.61 | 5.97 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.75 | 6.72 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.61 | 5.96 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.50 | 5.87 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.65 | 6.42 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.63 | 6.39 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.80 | 7.15 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.77 | 6.81 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.77 | 6.87 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.62 | 6.67 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.76 | 7.12 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.65 | 6.53 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.70 | 6.68 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.63 | 6.11 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.63 | 6.19 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.89* |
| schedule_tuned | - | +0.28 |
| schedule_replay | ppo_res_e10 | -0.91* / -0.35 / -0.39 |
| schedule_replay | ppo_res_lstm | +0.37 / +0.03 / +0.09 |
| discovery | ppo_res_e10 | -1.19* / -0.63 / -0.67* |
| discovery | ppo_res_lstm | +0.09 / -0.25 / -0.19 |
| feedback_det | ppo_res_e10 | +1.48* / +0.89* / +0.94* |
| feedback_det | ppo_res_lstm | +0.27 / +0.47 / -0.18 |
| feedback_sampled | ppo_res_e10 | +0.29 / +0.22 / +1.10* |
| feedback_sampled | ppo_res_lstm | +0.43* / +0.69* / +0.56 |
| noise | ppo_res_e10 | +0.80* / +0.69* / +0.14 |
| noise | ppo_res_lstm | -0.47* / -0.71* / -0.68* |
| policy_mean | ppo_res_e10 | -0.62* / -0.68 / -0.73* |
| policy_mean | ppo_res_lstm | -0.80* / -0.06 / -0.82* |
| beyond_mean | ppo_res_e10 | +1.20* / +1.22* / +1.28* |
| beyond_mean | ppo_res_lstm | +1.45* / +0.56* / +0.73* |
| vs_bar_det | ppo_res_e10 | +0.58* / +0.54* / +0.55* |
| vs_bar_det | ppo_res_lstm | +0.64* / +0.50 / -0.08 |
| vs_bar_sampled | ppo_res_e10 | +0.18 / +0.55 / +0.84* |
| vs_bar_sampled | ppo_res_lstm | +0.33 / +0.01 / -0.02 |
| vs_best10_det | ppo_res_e10 | +0.31 / +0.27 / +0.29 |
| vs_best10_det | ppo_res_lstm | +0.37 / +0.23 / -0.35 |
| total_det | ppo_res_e10 | +3.47* / +3.43* / +3.45* |
| total_det | ppo_res_lstm | +3.53* / +3.40* / +2.81* |

## bipopa_f18_d20 (Schaffers1000), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.36 | 6.62 |
| R1 | static | 0.93 | 7.81 |
| R1 | static_t1 | 0.92 | 7.83 |
| R1 | static_t2 | 0.96 | 7.87 |
| R1 | static_t3 | 0.94 | 7.87 |
| R1 | static_t4 | 0.80 | 7.61 |
| R1 | static_t5 | 0.96 | 7.90 |
| R1 | static_t6 | 0.95 | 7.93 |
| R1 | static_t7 | 0.93 | 7.81 |
| R1 | static_t8 | 0.95 | 7.91 |
| R1 | static_t9 | 0.92 | 7.84 |
| R2 | sched3 | 0.98 | 7.94 |
| R2 | sched3_t1 | 0.92 | 7.83 |
| R2 | sched3_t2 | 0.90 | 7.80 |
| R2 | sched3_t3 | 0.97 | 7.93 |
| R2 | sched3_t4 | 0.90 | 7.81 |
| R2 | sched3_t5 | 0.96 | 7.90 |
| R2 | sched3_t6 | 0.92 | 7.87 |
| R2 | sched3_t7 | 0.89 | 7.73 |
| R2 | sched3_t8 | 0.99 | 8.00 |
| R2 | sched3_t9 | 0.92 | 7.84 |
| R4det | ppo_res_e10_s3_tf | 1.00 | 8.00 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.99 | 7.99 |
| R4det | ppo_res_e10_s4_tf | 0.96 | 7.97 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.92 | 7.88 |
| R4det | ppo_res_e10_s5_tf | 0.94 | 7.79 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.98 | 7.97 |
| R4det | ppo_res_lstm_s3_tf | 1.00 | 8.00 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.97 | 7.90 |
| R4det | ppo_res_lstm_s4_tf | 0.97 | 7.95 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.96 | 7.84 |
| R4det | ppo_res_lstm_s5_tf | 0.98 | 8.00 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.96 | 7.91 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.88 | 7.78 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.89 | 7.92 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.92 | 7.91 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.94 | 7.88 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.93 | 7.90 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.94 | 7.91 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.95 | 7.92 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.89 | 7.75 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.95 | 7.85 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.99 | 7.99 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.96 | 7.91 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.84 | 7.70 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.92 | 7.83 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.90 | 7.79 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.87 | 7.75 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.92 | 7.90 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.96 | 7.94 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.87 | 7.80 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.25* |
| schedule_tuned | - | +0.06 |
| schedule_replay | ppo_res_e10 | +0.05 / -0.12 / -0.02 |
| schedule_replay | ppo_res_lstm | +0.12* / +0.04 / -0.18 |
| discovery | ppo_res_e10 | -0.00 / -0.17* / -0.07 |
| discovery | ppo_res_lstm | +0.06 / -0.01 / -0.23* |
| feedback_det | ppo_res_e10 | +0.08* / +0.21* / -0.06 |
| feedback_det | ppo_res_lstm | +0.01 / +0.03 / +0.30* |
| feedback_sampled | ppo_res_e10 | +0.16* / +0.10 / +0.22* |
| feedback_sampled | ppo_res_lstm | -0.00 / -0.11 / +0.12 |
| noise | ppo_res_e10 | -0.09 / +0.03 / -0.11 |
| noise | ppo_res_lstm | -0.09* / +0.03 / +0.10 |
| policy_mean | ppo_res_e10 | -0.09 / +0.05 / +0.03 |
| policy_mean | ppo_res_lstm | +0.00 / +0.02 / +0.04 |
| beyond_mean | ppo_res_e10 | +0.22* / +0.04 / -0.11 |
| beyond_mean | ppo_res_lstm | +0.12* / +0.05 / +0.08* |
| vs_bar_det | ppo_res_e10 | +0.13* / +0.09 / -0.08 |
| vs_bar_det | ppo_res_lstm | +0.13* / +0.08 / +0.12* |
| vs_bar_sampled | ppo_res_e10 | +0.12* / +0.01 / +0.10 |
| vs_bar_sampled | ppo_res_lstm | +0.02 / -0.04 / +0.04 |
| vs_best10_det | ppo_res_e10 | +0.13* / +0.09 / -0.08 |
| vs_best10_det | ppo_res_lstm | +0.13* / +0.08 / +0.12* |
| total_det | ppo_res_e10 | +1.38* / +1.34* / +1.17* |
| total_det | ppo_res_lstm | +1.38* / +1.33* / +1.37* |

## bipopa_f19_d20 (GriewankRosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.25 |
| R1 | static | 0.00 | 0.82 |
| R1 | static_t1 | 0.00 | 0.80 |
| R1 | static_t2 | 0.00 | 0.88 |
| R1 | static_t3 | 0.00 | 0.77 |
| R1 | static_t4 | 0.00 | 0.93 |
| R1 | static_t5 | 0.00 | 0.78 |
| R1 | static_t6 | 0.00 | 0.95 |
| R1 | static_t7 | 0.00 | 0.63 |
| R1 | static_t8 | 0.00 | 0.78 |
| R1 | static_t9 | 0.00 | 0.93 |
| R2 | sched3 | 0.00 | 0.95 |
| R2 | sched3_t1 | 0.00 | 0.96 |
| R2 | sched3_t2 | 0.00 | 0.98 |
| R2 | sched3_t3 | 0.00 | 0.91 |
| R2 | sched3_t4 | 0.00 | 1.02 |
| R2 | sched3_t5 | 0.00 | 0.87 |
| R2 | sched3_t6 | 0.00 | 0.93 |
| R2 | sched3_t7 | 0.00 | 0.91 |
| R2 | sched3_t8 | 0.00 | 0.90 |
| R2 | sched3_t9 | 0.00 | 0.91 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.99 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 1.03 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.95 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.97 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.99 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 1.04 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 1.00 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.94 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.97 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 1.02 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 1.02 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.95 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.86 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.82 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.83 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.62 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.73 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.71 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.96 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.97 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.96 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.77 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.97 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 1.02 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.91 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.91 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.87 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.90 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.89 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.52* |
| schedule_tuned | - | +0.21* |
| schedule_replay | ppo_res_e10 | +0.19* / +0.20* / +0.19* |
| schedule_replay | ppo_res_lstm | +0.00 / +0.20* / +0.25* |
| discovery | ppo_res_e10 | -0.02 / -0.01 / -0.02 |
| discovery | ppo_res_lstm | -0.21* / -0.00 / +0.04 |
| feedback_det | ppo_res_e10 | +0.03 / -0.01 / +0.04 |
| feedback_det | ppo_res_lstm | +0.23* / -0.00 / -0.00 |
| feedback_sampled | ppo_res_e10 | +0.11* / +0.08 / +0.14* |
| feedback_sampled | ppo_res_lstm | +0.07 / +0.12* / +0.05 |
| noise | ppo_res_e10 | -0.05 / -0.08 / -0.05 |
| noise | ppo_res_lstm | +0.10* / -0.07 / -0.13* |
| policy_mean | ppo_res_e10 | +0.09 / +0.05 / +0.06 |
| policy_mean | ppo_res_lstm | -0.14* / -0.03 / -0.05 |
| beyond_mean | ppo_res_e10 | +0.13* / +0.13* / +0.16* |
| beyond_mean | ppo_res_lstm | +0.38* / +0.24* / +0.30* |
| vs_bar_det | ppo_res_e10 | +0.01 / -0.03 / +0.02 |
| vs_bar_det | ppo_res_lstm | +0.02 / -0.01 / +0.04 |
| vs_bar_sampled | ppo_res_e10 | +0.05 / -0.01 / +0.07 |
| vs_bar_sampled | ppo_res_lstm | -0.04 / +0.05 / -0.03 |
| vs_best10_det | ppo_res_e10 | +0.08 / +0.04 / +0.08* |
| vs_best10_det | ppo_res_lstm | +0.09 / +0.06 / +0.10* |
| total_det | ppo_res_e10 | +0.74* / +0.70* / +0.74* |
| total_det | ppo_res_lstm | +0.75* / +0.72* / +0.77* |

## bipopa_f20_d20 (Schwefel), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.04 |
| R1 | static | 0.00 | 0.35 |
| R1 | static_t1 | 0.00 | 0.32 |
| R1 | static_t2 | 0.00 | 0.57 |
| R1 | static_t3 | 0.00 | 0.24 |
| R1 | static_t4 | 0.00 | 0.29 |
| R1 | static_t5 | 0.00 | 0.55 |
| R1 | static_t6 | 0.00 | 0.45 |
| R1 | static_t7 | 0.00 | 0.48 |
| R1 | static_t8 | 0.00 | 0.45 |
| R1 | static_t9 | 0.00 | 0.37 |
| R2 | sched3 | 0.00 | 0.43 |
| R2 | sched3_t1 | 0.00 | 0.26 |
| R2 | sched3_t2 | 0.00 | 0.57 |
| R2 | sched3_t3 | 0.00 | 0.26 |
| R2 | sched3_t4 | 0.00 | 0.38 |
| R2 | sched3_t5 | 0.02 | 0.47 |
| R2 | sched3_t6 | 0.00 | 0.50 |
| R2 | sched3_t7 | 0.00 | 0.48 |
| R2 | sched3_t8 | 0.00 | 0.48 |
| R2 | sched3_t9 | 0.00 | 0.44 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.75 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.09 | 1.38 |
| R4det | ppo_res_e10_s4_tf | 0.08 | 1.31 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.08 | 1.38 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.66 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.04 | 0.86 |
| R4det | ppo_res_lstm_s3_tf | 0.01 | 0.87 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.80 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.82 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.78 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.73 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.59 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.27 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.02 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.00 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.06 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.02 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.02 | 0.68 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.01 | 0.51 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.30 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.42 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.19 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.42 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.19 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.01 | 0.32 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.15 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.01 | 0.37 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.22 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.62* |
| schedule_tuned | - | -0.31* |
| schedule_replay | ppo_res_e10 | +0.10 / -0.07 / -0.27* |
| schedule_replay | ppo_res_lstm | -0.16 / -0.39* / -0.16 |
| discovery | ppo_res_e10 | +0.42* / +0.25* / +0.04 |
| discovery | ppo_res_lstm | +0.16* / -0.07 / +0.16* |
| feedback_det | ppo_res_e10 | +0.07 / +0.80* / +0.36* |
| feedback_det | ppo_res_lstm | +0.45* / +0.63* / +0.31* |
| feedback_sampled | ppo_res_e10 | +1.19* / +1.06* / +0.71* |
| feedback_sampled | ppo_res_lstm | +0.45* / +0.41* / +0.37* |
| noise | ppo_res_e10 | -0.49* / -0.19 / -0.15* |
| noise | ppo_res_lstm | -0.08 / +0.18* / -0.19* |
| policy_mean | ppo_res_e10 | -0.30* / -0.59* / -0.57* |
| policy_mean | ppo_res_lstm | -0.24* / -0.52* / -0.55* |
| beyond_mean | ppo_res_e10 | +0.48* / +1.33* / +0.66* |
| beyond_mean | ppo_res_lstm | +0.54* / +0.76* / +0.70* |
| vs_bar_det | ppo_res_e10 | +0.49* / +1.05* / +0.40* |
| vs_bar_det | ppo_res_lstm | +0.61* / +0.56* / +0.47* |
| vs_bar_sampled | ppo_res_e10 | +1.12* / +1.12* / +0.60* |
| vs_bar_sampled | ppo_res_lstm | +0.54* / +0.52* / +0.33* |
| vs_best10_det | ppo_res_e10 | +0.20 / +0.76* / +0.11 |
| vs_best10_det | ppo_res_lstm | +0.32* / +0.27* / +0.18 |
| total_det | ppo_res_e10 | +0.79* / +1.35* / +0.70* |
| total_det | ppo_res_lstm | +0.91* / +0.86* / +0.77* |

## bipopa_f21_d20 (Gallagher101), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.59 | 4.68 |
| R1 | static | 0.78 | 6.24 |
| R1 | static_t1 | 0.81 | 6.48 |
| R1 | static_t2 | 0.79 | 6.38 |
| R1 | static_t3 | 0.74 | 5.93 |
| R1 | static_t4 | 0.68 | 5.44 |
| R1 | static_t5 | 0.74 | 5.99 |
| R1 | static_t6 | 0.73 | 5.84 |
| R1 | static_t7 | 0.80 | 6.40 |
| R1 | static_t8 | 0.80 | 6.63 |
| R1 | static_t9 | 0.84 | 6.71 |
| R2 | sched3 | 0.83 | 6.78 |
| R2 | sched3_t1 | 0.77 | 6.17 |
| R2 | sched3_t2 | 0.79 | 6.38 |
| R2 | sched3_t3 | 0.81 | 6.48 |
| R2 | sched3_t4 | 0.68 | 5.44 |
| R2 | sched3_t5 | 0.83 | 6.64 |
| R2 | sched3_t6 | 0.73 | 5.85 |
| R2 | sched3_t7 | 0.74 | 6.13 |
| R2 | sched3_t8 | 0.80 | 6.63 |
| R2 | sched3_t9 | 0.77 | 6.16 |
| R4det | ppo_res_e10_s3_tf | 0.87 | 7.04 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.91 | 7.28 |
| R4det | ppo_res_e10_s4_tf | 0.88 | 7.05 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.88 | 7.05 |
| R4det | ppo_res_e10_s5_tf | 0.87 | 7.13 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.84 | 6.88 |
| R4det | ppo_res_lstm_s3_tf | 0.78 | 6.44 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.81 | 6.63 |
| R4det | ppo_res_lstm_s4_tf | 0.79 | 6.41 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.80 | 6.48 |
| R4det | ppo_res_lstm_s5_tf | 0.81 | 6.60 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.83 | 6.71 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.88 | 7.19 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.86 | 6.93 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.83 | 6.80 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.83 | 6.65 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.80 | 6.41 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.82 | 6.56 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.88 | 7.05 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.84 | 6.95 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.86 | 7.06 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.84 | 6.73 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.82 | 6.72 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.86 | 6.96 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.78 | 6.31 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.81 | 6.48 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.88 | 7.19 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.77 | 6.31 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.81 | 6.47 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.76 | 6.07 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.25* |
| schedule_tuned | - | +0.24 |
| schedule_replay | ppo_res_e10 | +1.12* / +1.02* / +1.13* |
| schedule_replay | ppo_res_lstm | +0.79* / +0.79* / +1.02* |
| discovery | ppo_res_e10 | +0.88* / +0.78* / +0.89* |
| discovery | ppo_res_lstm | +0.55 / +0.55 / +0.78* |
| feedback_det | ppo_res_e10 | -0.01 / +0.10 / +0.07 |
| feedback_det | ppo_res_lstm | -0.28 / -0.31 / -0.36 |
| feedback_sampled | ppo_res_e10 | +0.97* / +0.56* / -0.31 |
| feedback_sampled | ppo_res_lstm | +0.33 / +0.01 / +0.64 |
| noise | ppo_res_e10 | -0.74* / -0.47 / +0.13 |
| noise | ppo_res_lstm | -0.42 / -0.25 / -0.88* |
| policy_mean | ppo_res_e10 | +1.26* / +1.00* / +0.87* |
| policy_mean | ppo_res_lstm | +0.72 / +0.48 / +0.63 |
| beyond_mean | ppo_res_e10 | -0.16 / +0.12 / +0.33* |
| beyond_mean | ppo_res_lstm | -0.21 / +0.00 / +0.04 |
| vs_bar_det | ppo_res_e10 | +0.86* / +0.88* / +0.96* |
| vs_bar_det | ppo_res_lstm | +0.27 / +0.24 / +0.42 |
| vs_bar_sampled | ppo_res_e10 | +1.11* / +0.87* / +0.71* |
| vs_bar_sampled | ppo_res_lstm | +0.46 / +0.31 / +0.54 |
| vs_best10_det | ppo_res_e10 | +0.32 / +0.34 / +0.42 |
| vs_best10_det | ppo_res_lstm | -0.27 / -0.30 / -0.12 |
| total_det | ppo_res_e10 | +2.35* / +2.36* / +2.45* |
| total_det | ppo_res_lstm | +1.76* / +1.73* / +1.91* |

## bipopa_f22_d20 (Gallagher21), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.15 | 1.04 |
| R1 | static | 0.31 | 2.43 |
| R1 | static_t1 | 0.38 | 3.02 |
| R1 | static_t2 | 0.30 | 3.24 |
| R1 | static_t3 | 0.32 | 2.51 |
| R1 | static_t4 | 0.35 | 2.79 |
| R1 | static_t5 | 0.33 | 2.64 |
| R1 | static_t6 | 0.34 | 2.71 |
| R1 | static_t7 | 0.35 | 2.79 |
| R1 | static_t8 | 0.10 | 3.20 |
| R1 | static_t9 | 0.31 | 2.48 |
| R2 | sched3 | 0.26 | 2.45 |
| R2 | sched3_t1 | 0.27 | 2.56 |
| R2 | sched3_t2 | 0.30 | 3.24 |
| R2 | sched3_t3 | 0.26 | 3.06 |
| R2 | sched3_t4 | 0.37 | 2.93 |
| R2 | sched3_t5 | 0.39 | 3.09 |
| R2 | sched3_t6 | 0.34 | 2.71 |
| R2 | sched3_t7 | 0.37 | 2.95 |
| R2 | sched3_t8 | 0.42 | 3.62 |
| R2 | sched3_t9 | 0.28 | 2.22 |
| R4det | ppo_res_e10_s3_tf | 0.32 | 2.96 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.26 | 2.25 |
| R4det | ppo_res_e10_s4_tf | 0.25 | 3.25 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.22 | 3.05 |
| R4det | ppo_res_e10_s5_tf | 0.33 | 2.63 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.34 | 2.71 |
| R4det | ppo_res_lstm_s3_tf | 0.34 | 2.75 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.30 | 2.88 |
| R4det | ppo_res_lstm_s4_tf | 0.25 | 2.66 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.27 | 3.08 |
| R4det | ppo_res_lstm_s5_tf | 0.22 | 2.48 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.27 | 2.95 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.39 | 3.10 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.40 | 3.44 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.32 | 2.55 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.37 | 3.00 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.38 | 3.01 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.25 | 1.96 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.36 | 2.93 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.27 | 3.26 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.36 | 2.88 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.31 | 2.86 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.32 | 2.78 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.25 | 2.05 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.30 | 3.00 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.31 | 2.95 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.30 | 2.39 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.37 | 3.44 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.25 | 2.49 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.25 | 2.56 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.20* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | -0.30 / +0.02 / -0.36 |
| schedule_replay | ppo_res_lstm | -0.38 / -0.46 / -1.19* |
| discovery | ppo_res_e10 | -0.30 / +0.02 / -0.36 |
| discovery | ppo_res_lstm | -0.38 / -0.46 / -1.19* |
| feedback_det | ppo_res_e10 | +0.03 / -0.01 / -0.24 |
| feedback_det | ppo_res_lstm | -0.10 / -0.11 / +0.43 |
| feedback_sampled | ppo_res_e10 | -0.75* / +0.10 / +0.32 |
| feedback_sampled | ppo_res_lstm | -0.55 / +0.59 / +0.38 |
| noise | ppo_res_e10 | +0.07 / -0.31 / -0.49 |
| noise | ppo_res_lstm | +0.58 / -0.29 / +0.51 |
| policy_mean | ppo_res_e10 | -0.14 / +0.20 / -0.69 |
| policy_mean | ppo_res_lstm | -0.24 / -0.23 / -1.28* |
| beyond_mean | ppo_res_e10 | -0.14 / -0.19 / +0.08 |
| beyond_mean | ppo_res_lstm | -0.25 / -0.35 / +0.53 |
| vs_bar_det | ppo_res_e10 | -0.27 / +0.01 / -0.60 |
| vs_bar_det | ppo_res_lstm | -0.49 / -0.57* / -0.75 |
| vs_bar_sampled | ppo_res_e10 | -0.99* / -0.19 / -0.53 |
| vs_bar_sampled | ppo_res_lstm | -0.35 / -0.16 / -0.29 |
| vs_best10_det | ppo_res_e10 | -0.66 / -0.37 / -0.98* |
| vs_best10_det | ppo_res_lstm | -0.87* / -0.95* / -1.13* |
| total_det | ppo_res_e10 | +1.92* / +2.21* / +1.59* |
| total_det | ppo_res_lstm | +1.71* / +1.62* / +1.44* |

## bipopa_f23_d20 (Katsuura), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.01 | 1.54 |
| R1 | static | 0.10 | 2.83 |
| R1 | static_t1 | 0.04 | 2.41 |
| R1 | static_t2 | 0.00 | 2.41 |
| R1 | static_t3 | 0.09 | 2.77 |
| R1 | static_t4 | 0.00 | 2.28 |
| R1 | static_t5 | 0.08 | 2.22 |
| R1 | static_t6 | 0.00 | 2.39 |
| R1 | static_t7 | 0.00 | 2.22 |
| R1 | static_t8 | 0.00 | 2.08 |
| R1 | static_t9 | 0.00 | 2.68 |
| R2 | sched3 | 0.03 | 2.50 |
| R2 | sched3_t1 | 0.07 | 2.61 |
| R2 | sched3_t2 | 0.03 | 2.80 |
| R2 | sched3_t3 | 0.08 | 2.75 |
| R2 | sched3_t4 | 0.12 | 3.31 |
| R2 | sched3_t5 | 0.13 | 2.57 |
| R2 | sched3_t6 | 0.11 | 2.56 |
| R2 | sched3_t7 | 0.13 | 3.90 |
| R2 | sched3_t8 | 0.23 | 3.57 |
| R2 | sched3_t9 | 0.36 | 4.31 |
| R4det | ppo_res_e10_s3_tf | 0.13 | 3.00 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.08 | 3.02 |
| R4det | ppo_res_e10_s4_tf | 0.13 | 3.47 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.05 | 3.12 |
| R4det | ppo_res_e10_s5_tf | 0.08 | 2.93 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.08 | 3.20 |
| R4det | ppo_res_lstm_s3_tf | 0.37 | 4.98 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.32 | 4.72 |
| R4det | ppo_res_lstm_s4_tf | 0.29 | 4.37 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.32 | 4.65 |
| R4det | ppo_res_lstm_s5_tf | 0.18 | 4.61 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.11 | 4.00 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.05 | 2.45 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 2.73 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 2.41 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.08 | 2.68 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.05 | 2.52 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.01 | 2.74 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.10 | 2.86 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.01 | 2.90 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.02 | 2.92 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.21 | 3.50 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.10 | 3.01 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.05 | 2.51 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.05 | 2.52 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.02 | 2.72 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.04 | 3.01 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.12 | 3.46 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.09 | 2.91 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.09 | 3.45 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.87* |
| schedule_tuned | - | +0.09 |
| schedule_replay | ppo_res_e10 | +0.45* / +0.49* / +0.51* |
| schedule_replay | ppo_res_lstm | +1.09* / +0.60* / +0.10 |
| discovery | ppo_res_e10 | +0.35 / +0.40 / +0.42* |
| discovery | ppo_res_lstm | +0.99* / +0.51* / +0.01 |
| feedback_det | ppo_res_e10 | +0.14 / +0.57 / +0.01 |
| feedback_det | ppo_res_lstm | +1.48* / +1.36* / +2.10* |
| feedback_sampled | ppo_res_e10 | +0.50* / +0.40* / +0.19 |
| feedback_sampled | ppo_res_lstm | +1.26* / +1.74* / +0.55* |
| noise | ppo_res_e10 | -0.34 / -0.18 / +0.08 |
| noise | ppo_res_lstm | -0.04 / -0.10 / +0.94* |
| policy_mean | ppo_res_e10 | +0.04 / +0.32 / +0.01 |
| policy_mean | ppo_res_lstm | +0.27 / +0.11 / +0.33 |
| beyond_mean | ppo_res_e10 | +0.55* / +0.74* / +0.52* |
| beyond_mean | ppo_res_lstm | +2.30* / +1.86* / +1.87* |
| vs_bar_det | ppo_res_e10 | +0.50* / +0.97* / +0.43 |
| vs_bar_det | ppo_res_lstm | +2.47* / +1.87* / +2.11* |
| vs_bar_sampled | ppo_res_e10 | +0.52* / +0.61* / +0.69* |
| vs_bar_sampled | ppo_res_lstm | +2.21* / +2.14* / +1.50* |
| vs_best10_det | ppo_res_e10 | -1.30* / -0.83* / -1.37* |
| vs_best10_det | ppo_res_lstm | +0.67 / +0.07 / +0.30 |
| total_det | ppo_res_e10 | +1.47* / +1.94* / +1.40* |
| total_det | ppo_res_lstm | +3.44* / +2.84* / +3.07* |

## bipopa_f24_d20 (LunacekBiRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.32 |
| R1 | static | 0.00 | -0.95 |
| R1 | static_t1 | 0.00 | -0.90 |
| R1 | static_t2 | 0.00 | -0.93 |
| R1 | static_t3 | 0.00 | -1.11 |
| R1 | static_t4 | 0.00 | -1.12 |
| R1 | static_t5 | 0.00 | -0.97 |
| R1 | static_t6 | 0.00 | -0.96 |
| R1 | static_t7 | 0.00 | -1.00 |
| R1 | static_t8 | 0.00 | -0.95 |
| R1 | static_t9 | 0.00 | -0.91 |
| R2 | sched3 | 0.00 | -0.95 |
| R2 | sched3_t1 | 0.00 | -0.87 |
| R2 | sched3_t2 | 0.00 | -0.89 |
| R2 | sched3_t3 | 0.00 | -0.98 |
| R2 | sched3_t4 | 0.00 | -1.02 |
| R2 | sched3_t5 | 0.00 | -0.94 |
| R2 | sched3_t6 | 0.00 | -0.92 |
| R2 | sched3_t7 | 0.00 | -0.94 |
| R2 | sched3_t8 | 0.00 | -0.91 |
| R2 | sched3_t9 | 0.00 | -0.85 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -0.92 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | -0.96 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -0.94 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -0.95 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.93 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -0.92 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | -0.91 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -0.91 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -0.94 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | -0.89 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | -0.91 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | -0.95 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.94 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.98 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.99 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.98 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.94 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.98 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.95 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.97 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.94 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.95 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.93 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.39* |
| schedule_tuned | - | -0.04 |
| schedule_replay | ppo_res_e10 | -0.04 / -0.06 / -0.04 |
| schedule_replay | ppo_res_lstm | -0.01 / -0.05 / -0.02 |
| discovery | ppo_res_e10 | +0.01 / -0.01 / -0.00 |
| discovery | ppo_res_lstm | +0.04 / -0.01 / +0.03 |
| feedback_det | ppo_res_e10 | +0.05 / +0.05 / +0.05 |
| feedback_det | ppo_res_lstm | +0.03 / +0.05 / +0.04 |
| feedback_sampled | ppo_res_e10 | +0.02 / +0.01 / +0.02 |
| feedback_sampled | ppo_res_lstm | +0.04 / +0.10* / -0.02 |
| noise | ppo_res_e10 | -0.02 / +0.02 / +0.04 |
| noise | ppo_res_lstm | -0.01 / -0.01 / +0.02 |
| policy_mean | ppo_res_e10 | -0.01 / -0.04 / -0.04 |
| policy_mean | ppo_res_lstm | -0.03 / -0.04 / -0.05 |
| beyond_mean | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| beyond_mean | ppo_res_lstm | +0.05 / +0.04 / +0.07* |
| vs_bar_det | ppo_res_e10 | +0.06 / +0.04 / +0.05 |
| vs_bar_det | ppo_res_lstm | +0.06 / +0.04 / +0.07 |
| vs_bar_sampled | ppo_res_e10 | +0.01 / +0.02 / +0.06 |
| vs_bar_sampled | ppo_res_lstm | +0.06 / +0.08 / +0.03 |
| vs_best10_det | ppo_res_e10 | -0.00 / -0.02 / -0.02 |
| vs_best10_det | ppo_res_lstm | -0.00 / -0.02 / +0.01 |
| total_det | ppo_res_e10 | +0.40* / +0.39* / +0.39* |
| total_det | ppo_res_lstm | +0.41* / +0.39* / +0.41* |

## bipopa_cec22_f07_d20 (CEC22-HF10), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.36 |
| R1 | static | 0.00 | -0.23 |
| R1 | static_t1 | 0.00 | -0.48 |
| R1 | static_t2 | 0.00 | -0.44 |
| R1 | static_t3 | 0.00 | -0.23 |
| R1 | static_t4 | 0.00 | -0.20 |
| R1 | static_t5 | 0.00 | 0.04 |
| R1 | static_t6 | 0.00 | -0.70 |
| R1 | static_t7 | 0.00 | -0.41 |
| R1 | static_t8 | 0.00 | 0.14 |
| R1 | static_t9 | 0.00 | -0.75 |
| R2 | sched3 | 0.00 | 0.39 |
| R2 | sched3_t1 | 0.00 | -0.37 |
| R2 | sched3_t2 | 0.00 | 0.88 |
| R2 | sched3_t3 | 0.00 | -0.32 |
| R2 | sched3_t4 | 0.00 | 0.40 |
| R2 | sched3_t5 | 0.00 | -0.24 |
| R2 | sched3_t6 | 0.00 | 0.74 |
| R2 | sched3_t7 | 0.00 | 0.20 |
| R2 | sched3_t8 | 0.00 | 1.13 |
| R2 | sched3_t9 | 0.00 | 0.33 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -0.13 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.38 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.44 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.75 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.07 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -0.12 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.04 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.04 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.60 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.22 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.20 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.73 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.07 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.41 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.52 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.75 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.79 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.93 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.83 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.26 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.22 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.30 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.39 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.40 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.10 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.09 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.30 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.26 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.17 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.27 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.92* |
| schedule_tuned | - | +1.32* |
| schedule_replay | ppo_res_e10 | +1.27* / +0.18 / +0.22* |
| schedule_replay | ppo_res_lstm | +0.15 / +0.83* / +0.84* |
| discovery | ppo_res_e10 | -0.05 / -1.14* / -1.10* |
| discovery | ppo_res_lstm | -1.18* / -0.49 / -0.48 |
| feedback_det | ppo_res_e10 | -0.96* / +0.70* / +0.14 |
| feedback_det | ppo_res_lstm | +0.33 / +0.21 / -0.20 |
| feedback_sampled | ppo_res_e10 | +0.27 / +0.84* / +0.18 |
| feedback_sampled | ppo_res_lstm | +0.30 / +0.05 / +0.99* |
| noise | ppo_res_e10 | -0.73 / +0.17 / -0.08 |
| noise | ppo_res_lstm | +0.04 / -0.22 / -0.67* |
| policy_mean | ppo_res_e10 | +0.51* / +0.03 / -0.07 |
| policy_mean | ppo_res_lstm | -0.31 / -0.35 / -0.49* |
| beyond_mean | ppo_res_e10 | -0.20 / +0.85* / +0.44* |
| beyond_mean | ppo_res_lstm | +0.79* / +1.39* / +1.13* |
| vs_bar_det | ppo_res_e10 | -1.01* / -0.44 / -0.96* |
| vs_bar_det | ppo_res_lstm | -0.85* / -0.28 / -0.68 |
| vs_bar_sampled | ppo_res_e10 | -0.50 / -0.14 / -1.01* |
| vs_bar_sampled | ppo_res_lstm | -0.84* / -0.66 / -0.16 |
| vs_best10_det | ppo_res_e10 | -1.26* / -0.69 / -1.20* |
| vs_best10_det | ppo_res_lstm | -1.09* / -0.53 / -0.93* |
| total_det | ppo_res_e10 | +1.24* / +1.80* / +1.29* |
| total_det | ppo_res_lstm | +1.40* / +1.96* / +1.57* |

## bipopa_cec22_f07_d20 (CEC22-HF10), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.44 |
| R1 | static | 0.00 | -0.64 |
| R1 | static_t1 | 0.00 | -0.71 |
| R1 | static_t2 | 0.00 | -0.60 |
| R1 | static_t3 | 0.00 | -0.56 |
| R1 | static_t4 | 0.00 | -0.65 |
| R1 | static_t5 | 0.00 | -0.52 |
| R1 | static_t6 | 0.00 | -0.92 |
| R1 | static_t7 | 0.00 | -0.32 |
| R1 | static_t8 | 0.00 | -0.55 |
| R1 | static_t9 | 0.00 | -0.53 |
| R2 | sched3 | 0.00 | -0.27 |
| R2 | sched3_t1 | 0.00 | -0.57 |
| R2 | sched3_t2 | 0.00 | 0.35 |
| R2 | sched3_t3 | 0.00 | -0.41 |
| R2 | sched3_t4 | 0.00 | -0.10 |
| R2 | sched3_t5 | 0.00 | -0.48 |
| R2 | sched3_t6 | 0.00 | -0.01 |
| R2 | sched3_t7 | 0.00 | 0.50 |
| R2 | sched3_t8 | 0.00 | 0.09 |
| R2 | sched3_t9 | 0.00 | -0.42 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.21 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.15 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -0.03 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -0.18 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.37 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -0.38 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.05 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -0.28 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -0.02 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.03 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.11 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.41 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.70 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.47 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.64 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.81 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.37 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.89 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.30 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.21 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.44 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.41 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.19 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.06 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.01 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.36 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.57 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.18 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.08 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.18 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.84* |
| schedule_tuned | - | +0.95* |
| schedule_replay | ppo_res_e10 | +0.90* / +0.39 / +0.16 |
| schedule_replay | ppo_res_lstm | +0.19 / +0.41* / +0.67* |
| discovery | ppo_res_e10 | -0.05 / -0.56 / -0.79* |
| discovery | ppo_res_lstm | -0.76* / -0.54* / -0.29 |
| feedback_det | ppo_res_e10 | -0.09 / +0.18 / +0.07 |
| feedback_det | ppo_res_lstm | +0.46* / +0.17 / +0.05 |
| feedback_sampled | ppo_res_e10 | +0.16 / +0.19 / +0.19 |
| feedback_sampled | ppo_res_lstm | -0.10 / -0.05 / +0.59* |
| noise | ppo_res_e10 | -0.31 / -0.15 / -0.13 |
| noise | ppo_res_lstm | +0.23 / +0.27 / -0.25 |
| policy_mean | ppo_res_e10 | -0.10 / +0.14 / -0.04 |
| policy_mean | ppo_res_lstm | -0.21 / +0.23 / -0.29* |
| beyond_mean | ppo_res_e10 | +0.91* / +0.44 / +0.27 |
| beyond_mean | ppo_res_lstm | +0.86* / +0.35 / +1.01* |
| vs_bar_det | ppo_res_e10 | -0.14 / -0.38 / -0.72* |
| vs_bar_det | ppo_res_lstm | -0.30 / -0.37 / -0.24 |
| vs_bar_sampled | ppo_res_e10 | -0.20 / -0.53 / -0.73* |
| vs_bar_sampled | ppo_res_lstm | -0.63* / -0.32 / +0.06 |
| vs_best10_det | ppo_res_e10 | +0.12 / -0.12 / -0.46 |
| vs_best10_det | ppo_res_lstm | -0.04 / -0.11 / +0.02 |
| total_det | ppo_res_e10 | +1.64* / +1.41* / +1.07* |
| total_det | ppo_res_lstm | +1.49* / +1.42* / +1.55* |

## bipopa_cec22_f08_d20 (CEC22-HF06), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.34 |
| R1 | static | 0.00 | -1.17 |
| R1 | static_t1 | 0.00 | -1.17 |
| R1 | static_t2 | 0.00 | -1.12 |
| R1 | static_t3 | 0.00 | -1.12 |
| R1 | static_t4 | 0.00 | -1.27 |
| R1 | static_t5 | 0.00 | -1.23 |
| R1 | static_t6 | 0.00 | -1.12 |
| R1 | static_t7 | 0.00 | -1.19 |
| R1 | static_t8 | 0.00 | -1.26 |
| R1 | static_t9 | 0.00 | -1.22 |
| R2 | sched3 | 0.00 | -0.94 |
| R2 | sched3_t1 | 0.00 | -1.09 |
| R2 | sched3_t2 | 0.00 | -1.05 |
| R2 | sched3_t3 | 0.00 | -1.09 |
| R2 | sched3_t4 | 0.00 | -1.03 |
| R2 | sched3_t5 | 0.00 | -0.94 |
| R2 | sched3_t6 | 0.00 | -1.12 |
| R2 | sched3_t7 | 0.00 | -0.94 |
| R2 | sched3_t8 | 0.00 | -0.97 |
| R2 | sched3_t9 | 0.00 | -1.05 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -0.91 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | -0.96 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -1.02 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -0.98 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.95 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -1.04 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | -1.04 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -1.02 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -0.99 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | -0.90 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | -1.15 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | -1.11 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -1.26 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.19 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -1.11 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -1.18 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -1.21 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -1.16 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -1.04 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -1.16 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -1.08 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -1.07 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -1.11 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -1.11 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -1.21 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.96 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.96 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -1.16 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.22* |
| schedule_tuned | - | +0.03 |
| schedule_replay | ppo_res_e10 | +0.15 / +0.08 / -0.04 |
| schedule_replay | ppo_res_lstm | +0.04 / +0.05 / +0.13 |
| discovery | ppo_res_e10 | +0.12 / +0.05 / -0.07 |
| discovery | ppo_res_lstm | +0.01 / +0.02 / +0.09 |
| feedback_det | ppo_res_e10 | +0.05 / +0.02 / +0.22* |
| feedback_det | ppo_res_lstm | +0.04 / +0.08 / -0.15 |
| feedback_sampled | ppo_res_e10 | +0.14 / +0.13 / +0.17 |
| feedback_sampled | ppo_res_lstm | -0.07 / +0.06 / +0.05 |
| noise | ppo_res_e10 | -0.14 / -0.07 / -0.04 |
| noise | ppo_res_lstm | +0.12 / +0.11 / -0.17 |
| policy_mean | ppo_res_e10 | -0.14 / -0.07 / +0.01 |
| policy_mean | ppo_res_lstm | -0.06 / -0.09 / -0.04 |
| beyond_mean | ppo_res_e10 | +0.35* / +0.17 / +0.16 |
| beyond_mean | ppo_res_lstm | +0.14 / +0.22* / +0.02 |
| vs_bar_det | ppo_res_e10 | +0.18 / +0.07 / +0.14 |
| vs_bar_det | ppo_res_lstm | +0.05 / +0.10 / -0.06 |
| vs_bar_sampled | ppo_res_e10 | +0.13 / +0.11 / +0.05 |
| vs_bar_sampled | ppo_res_lstm | +0.07 / +0.19 / -0.02 |
| vs_best10_det | ppo_res_e10 | +0.14 / +0.03 / +0.10 |
| vs_best10_det | ppo_res_lstm | +0.01 / +0.07 / -0.10 |
| total_det | ppo_res_e10 | +0.43* / +0.32* / +0.39* |
| total_det | ppo_res_lstm | +0.30* / +0.35* / +0.19* |

## bipopa_cec22_f08_d20 (CEC22-HF06), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.37 |
| R1 | static | 0.00 | -1.08 |
| R1 | static_t1 | 0.00 | -1.19 |
| R1 | static_t2 | 0.00 | -1.01 |
| R1 | static_t3 | 0.00 | -1.11 |
| R1 | static_t4 | 0.00 | -1.17 |
| R1 | static_t5 | 0.00 | -1.05 |
| R1 | static_t6 | 0.00 | -1.18 |
| R1 | static_t7 | 0.00 | -0.97 |
| R1 | static_t8 | 0.00 | -0.93 |
| R1 | static_t9 | 0.00 | -1.17 |
| R2 | sched3 | 0.00 | -0.81 |
| R2 | sched3_t1 | 0.00 | -0.89 |
| R2 | sched3_t2 | 0.00 | -0.94 |
| R2 | sched3_t3 | 0.00 | -0.75 |
| R2 | sched3_t4 | 0.00 | -0.83 |
| R2 | sched3_t5 | 0.00 | -0.73 |
| R2 | sched3_t6 | 0.00 | -1.18 |
| R2 | sched3_t7 | 0.00 | -0.85 |
| R2 | sched3_t8 | 0.00 | -0.77 |
| R2 | sched3_t9 | 0.00 | -0.88 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -0.64 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | -0.57 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -0.86 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -0.78 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.78 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -0.71 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | -0.84 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -0.85 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -0.72 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | -0.74 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | -0.97 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | -0.88 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -1.06 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.11 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -1.07 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -1.13 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -1.09 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -1.10 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.83 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.87 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -1.06 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.85 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.93 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -1.06 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -1.03 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -1.03 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -1.04 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.98 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -1.08 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.35* |
| schedule_tuned | - | +0.26* |
| schedule_replay | ppo_res_e10 | +0.18* / +0.15 / -0.04 |
| schedule_replay | ppo_res_lstm | +0.17 / +0.09 / -0.05 |
| discovery | ppo_res_e10 | -0.08 / -0.11 / -0.30* |
| discovery | ppo_res_lstm | -0.09 / -0.17* / -0.31* |
| feedback_det | ppo_res_e10 | +0.19* / +0.01 / +0.28* |
| feedback_det | ppo_res_lstm | +0.00 / +0.20* / +0.10 |
| feedback_sampled | ppo_res_e10 | +0.41* / +0.25* / +0.32* |
| feedback_sampled | ppo_res_lstm | +0.19* / +0.24* / +0.19* |
| noise | ppo_res_e10 | -0.15* / -0.16* / +0.03 |
| noise | ppo_res_lstm | -0.20* / -0.05 / -0.01 |
| policy_mean | ppo_res_e10 | -0.05 / -0.09 / -0.06 |
| policy_mean | ppo_res_lstm | -0.12 / -0.07 / -0.08 |
| beyond_mean | ppo_res_e10 | +0.42* / +0.25* / +0.29* |
| beyond_mean | ppo_res_lstm | +0.29* / +0.37* / +0.13 |
| vs_bar_det | ppo_res_e10 | +0.12 / -0.10 / -0.03 |
| vs_bar_det | ppo_res_lstm | -0.09 / +0.03 / -0.21* |
| vs_bar_sampled | ppo_res_e10 | +0.18 / -0.03 / +0.05 |
| vs_bar_sampled | ppo_res_lstm | -0.10 / +0.01 / -0.13* |
| vs_best10_det | ppo_res_e10 | +0.24* / +0.02 / +0.10 |
| vs_best10_det | ppo_res_lstm | +0.03 / +0.16 / -0.09 |
| total_det | ppo_res_e10 | +0.73* / +0.51* / +0.59* |
| total_det | ppo_res_lstm | +0.53* / +0.65* / +0.40* |

## lshade_cec22_f10_d20 (CEC22-CF02), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.00 |
| R1 | static | 0.70 | 5.98 |
| R1 | static_t1 | 0.87 | 7.12 |
| R1 | static_t2 | 0.80 | 6.65 |
| R1 | static_t3 | 0.98 | 7.89 |
| R1 | static_t4 | 0.87 | 7.10 |
| R1 | static_t5 | 0.93 | 7.56 |
| R1 | static_t6 | 0.85 | 7.02 |
| R1 | static_t7 | 0.83 | 6.89 |
| R1 | static_t8 | 0.92 | 7.44 |
| R1 | static_t9 | 0.72 | 6.06 |
| R2 | sched3 | 0.90 | 7.35 |
| R2 | sched3_t1 | 0.93 | 7.57 |
| R2 | sched3_t2 | 0.93 | 7.57 |
| R2 | sched3_t3 | 0.83 | 6.91 |
| R2 | sched3_t4 | 0.95 | 7.64 |
| R2 | sched3_t5 | 0.90 | 7.35 |
| R2 | sched3_t6 | 0.90 | 7.35 |
| R2 | sched3_t7 | 0.92 | 7.45 |
| R2 | sched3_t8 | 0.95 | 7.67 |
| R2 | sched3_t9 | 0.90 | 7.35 |
| R4det | ppo_res_e10_s3_tf | 0.90 | 7.35 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.90 | 7.33 |
| R4det | ppo_res_e10_s4_tf | 0.97 | 7.78 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.92 | 7.46 |
| R4det | ppo_res_e10_s5_tf | 0.97 | 7.78 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.90 | 7.35 |
| R4det | ppo_res_lstm_s3_tf | 0.90 | 7.33 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.78 | 6.59 |
| R4det | ppo_res_lstm_s4_tf | 0.93 | 7.57 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.95 | 7.65 |
| R4det | ppo_res_lstm_s5_tf | 0.95 | 7.68 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.93 | 7.56 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.95 | 7.68 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.95 | 7.67 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.93 | 7.56 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.87 | 7.12 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.95 | 7.68 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.80 | 6.70 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.85 | 7.02 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.92 | 7.46 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.88 | 7.23 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.88 | 7.23 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.90 | 7.34 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.88 | 7.24 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.85 | 7.02 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.88 | 7.24 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.83 | 6.91 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.87 | 7.13 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.98 | 7.89 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.93 | 7.57 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +8.66* |
| schedule_tuned | - | +0.91* |
| schedule_replay | ppo_res_e10 | +0.37 / +0.80* / +0.57 |
| schedule_replay | ppo_res_lstm | +0.58 / +0.68 / +0.59 |
| discovery | ppo_res_e10 | -0.55 / -0.11 / -0.34 |
| discovery | ppo_res_lstm | -0.33 / -0.23 / -0.32 |
| feedback_det | ppo_res_e10 | +0.32 / +0.32 / +0.55 |
| feedback_det | ppo_res_lstm | +0.10 / +0.23 / +0.43 |
| feedback_sampled | ppo_res_e10 | +0.31 / +0.22 / +0.44 |
| feedback_sampled | ppo_res_lstm | -0.54 / -0.24 / -0.01 |
| noise | ppo_res_e10 | +0.00 / -0.22 / -0.32 |
| noise | ppo_res_lstm | -0.10 / +0.55 / +0.32 |
| policy_mean | ppo_res_e10 | +1.02* / +1.02* / +0.90* |
| policy_mean | ppo_res_lstm | +0.47 / +1.02* / +0.05 |
| beyond_mean | ppo_res_e10 | -0.33 / +0.11 / +0.22 |
| beyond_mean | ppo_res_lstm | +0.21 / -0.11 / +0.97* |
| vs_bar_det | ppo_res_e10 | -0.22 / +0.21 / +0.22 |
| vs_bar_det | ppo_res_lstm | -0.23 / -0.00 / +0.11 |
| vs_bar_sampled | ppo_res_e10 | -0.23 / -0.11 / -0.22 |
| vs_bar_sampled | ppo_res_lstm | -0.97* / +0.08 / -0.01 |
| vs_best10_det | ppo_res_e10 | -0.32 / +0.11 / +0.11 |
| vs_best10_det | ppo_res_lstm | -0.34 / -0.10 / +0.01 |
| total_det | ppo_res_e10 | +9.35* / +9.78* / +9.78* |
| total_det | ppo_res_lstm | +9.33* / +9.57* / +9.68* |

## lshade_cec22_f10_d20 (CEC22-CF02), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.02 | -1.89 |
| R1 | static | 0.86 | 7.05 |
| R1 | static_t1 | 0.92 | 7.47 |
| R1 | static_t2 | 0.93 | 7.52 |
| R1 | static_t3 | 1.00 | 8.00 |
| R1 | static_t4 | 0.95 | 7.65 |
| R1 | static_t5 | 0.95 | 7.67 |
| R1 | static_t6 | 0.93 | 7.52 |
| R1 | static_t7 | 0.88 | 7.18 |
| R1 | static_t8 | 0.99 | 7.94 |
| R1 | static_t9 | 0.89 | 7.30 |
| R2 | sched3 | 0.97 | 7.80 |
| R2 | sched3_t1 | 0.98 | 7.87 |
| R2 | sched3_t2 | 0.96 | 7.73 |
| R2 | sched3_t3 | 0.97 | 7.81 |
| R2 | sched3_t4 | 0.98 | 7.87 |
| R2 | sched3_t5 | 0.97 | 7.79 |
| R2 | sched3_t6 | 0.98 | 7.87 |
| R2 | sched3_t7 | 0.96 | 7.74 |
| R2 | sched3_t8 | 0.95 | 7.67 |
| R2 | sched3_t9 | 0.97 | 7.81 |
| R4det | ppo_res_e10_s3_tf | 0.95 | 7.68 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.94 | 7.61 |
| R4det | ppo_res_e10_s4_tf | 0.93 | 7.54 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.96 | 7.74 |
| R4det | ppo_res_e10_s5_tf | 0.94 | 7.61 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.95 | 7.67 |
| R4det | ppo_res_lstm_s3_tf | 0.96 | 7.74 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.95 | 7.67 |
| R4det | ppo_res_lstm_s4_tf | 0.98 | 7.87 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.94 | 7.61 |
| R4det | ppo_res_lstm_s5_tf | 0.97 | 7.81 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.95 | 7.67 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.93 | 7.54 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.90 | 7.34 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.93 | 7.53 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.98 | 7.85 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.95 | 7.66 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.95 | 7.65 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.94 | 7.61 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.94 | 7.60 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.94 | 7.61 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.94 | 7.61 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.98 | 7.87 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.98 | 7.87 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.93 | 7.54 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.98 | 7.86 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.96 | 7.74 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.95 | 7.65 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.99 | 7.94 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.96 | 7.73 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +9.41* |
| schedule_tuned | - | +0.35 |
| schedule_replay | ppo_res_e10 | +0.09 / +0.08 / +0.09 |
| schedule_replay | ppo_res_lstm | +0.09 / +0.35 / +0.35 |
| discovery | ppo_res_e10 | -0.26 / -0.27 / -0.26 |
| discovery | ppo_res_lstm | -0.26 / -0.00 / -0.00 |
| feedback_det | ppo_res_e10 | +0.06 / -0.06 / +0.00 |
| feedback_det | ppo_res_lstm | +0.13 / +0.00 / -0.06 |
| feedback_sampled | ppo_res_e10 | +0.07 / -0.12 / -0.07 |
| feedback_sampled | ppo_res_lstm | +0.02 / -0.33* / -0.06 |
| noise | ppo_res_e10 | -0.07 / +0.26* / +0.13 |
| noise | ppo_res_lstm | +0.05 / +0.07 / -0.14 |
| policy_mean | ppo_res_e10 | +0.02 / -0.18 / +0.01 |
| policy_mean | ppo_res_lstm | +0.33* / +0.14 / +0.13 |
| beyond_mean | ppo_res_e10 | +0.14 / +0.20 / +0.08 |
| beyond_mean | ppo_res_lstm | -0.11 / +0.21 / +0.16 |
| vs_bar_det | ppo_res_e10 | -0.20 / -0.33 / -0.26 |
| vs_bar_det | ppo_res_lstm | -0.13 / -0.00 / -0.06 |
| vs_bar_sampled | ppo_res_e10 | -0.26 / -0.13 / -0.20 |
| vs_bar_sampled | ppo_res_lstm | -0.20 / -0.26 / -0.20 |
| vs_best10_det | ppo_res_e10 | +0.00 / -0.13 / -0.06 |
| vs_best10_det | ppo_res_lstm | +0.06 / +0.19 / +0.13 |
| total_det | ppo_res_e10 | +9.56* / +9.43* / +9.50* |
| total_det | ppo_res_lstm | +9.62* / +9.75* / +9.69* |

## jso_cec22_f06_d20 (CEC22-HF02), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.33 |
| R1 | static | 0.00 | 0.32 |
| R1 | static_t1 | 0.00 | 0.32 |
| R1 | static_t2 | 0.00 | 0.31 |
| R1 | static_t3 | 0.00 | 0.31 |
| R1 | static_t4 | 0.00 | 0.34 |
| R1 | static_t5 | 0.00 | 0.34 |
| R1 | static_t6 | 0.00 | 0.32 |
| R1 | static_t7 | 0.00 | 0.32 |
| R1 | static_t8 | 0.00 | 0.32 |
| R1 | static_t9 | 0.00 | 0.36 |
| R2 | sched3 | 0.00 | 0.35 |
| R2 | sched3_t1 | 0.00 | 0.34 |
| R2 | sched3_t2 | 0.00 | 0.34 |
| R2 | sched3_t3 | 0.00 | 0.33 |
| R2 | sched3_t4 | 0.00 | 0.34 |
| R2 | sched3_t5 | 0.00 | 0.33 |
| R2 | sched3_t6 | 0.00 | 0.34 |
| R2 | sched3_t7 | 0.00 | 0.32 |
| R2 | sched3_t8 | 0.00 | 0.34 |
| R2 | sched3_t9 | 0.00 | 0.36 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.35 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.34 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.33 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.33 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.35 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.35 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.35 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.35 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.94 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.01 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.33 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.35 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.36 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.34 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | -0.01 |
| schedule_tuned | - | +0.02 |
| schedule_replay | ppo_res_e10 | +0.01 / +0.01 / +0.01 |
| schedule_replay | ppo_res_lstm | +0.03* / +0.02* / +0.01 |
| discovery | ppo_res_e10 | -0.01 / -0.00 / -0.01 |
| discovery | ppo_res_lstm | +0.01 / +0.00 / -0.01 |
| feedback_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| feedback_det | ppo_res_lstm | -0.01 / -0.00 / +0.01 |
| feedback_sampled | ppo_res_e10 | +0.01 / -0.02 / -0.01 |
| feedback_sampled | ppo_res_lstm | +0.01 / +0.01 / +0.01 |
| noise | ppo_res_e10 | +0.00 / +0.02* / +0.03* |
| noise | ppo_res_lstm | -0.01 / +0.00 / +0.01 |
| policy_mean | ppo_res_e10 | +0.01 / -1.26* / -0.33* |
| policy_mean | ppo_res_lstm | +0.01 / +0.02* / +0.02 |
| beyond_mean | ppo_res_e10 | +0.01 / +1.28* / +0.34* |
| beyond_mean | ppo_res_lstm | +0.01 / -0.00 / +0.00 |
| vs_bar_det | ppo_res_e10 | +0.01 / +0.00 / -0.01 |
| vs_bar_det | ppo_res_lstm | -0.00 / -0.00 / -0.00 |
| vs_bar_sampled | ppo_res_e10 | +0.01 / -0.00 / +0.01 |
| vs_bar_sampled | ppo_res_lstm | +0.01 / +0.01 / +0.01 |
| vs_best10_det | ppo_res_e10 | +0.01 / +0.00 / -0.01 |
| vs_best10_det | ppo_res_lstm | -0.00 / -0.00 / -0.00 |
| total_det | ppo_res_e10 | +0.01 / +0.00 / -0.00 |
| total_det | ppo_res_lstm | -0.00 / +0.00 / +0.00 |

## jso_cec22_f06_d20 (CEC22-HF02), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.16 |
| R1 | static | 0.00 | 0.33 |
| R1 | static_t1 | 0.00 | 0.33 |
| R1 | static_t2 | 0.00 | 0.36 |
| R1 | static_t3 | 0.00 | 0.37 |
| R1 | static_t4 | 0.00 | 0.34 |
| R1 | static_t5 | 0.00 | 0.36 |
| R1 | static_t6 | 0.00 | 0.36 |
| R1 | static_t7 | 0.00 | 0.32 |
| R1 | static_t8 | 0.00 | 0.32 |
| R1 | static_t9 | 0.00 | 0.25 |
| R2 | sched3 | 0.00 | 0.36 |
| R2 | sched3_t1 | 0.00 | 0.31 |
| R2 | sched3_t2 | 0.00 | 0.34 |
| R2 | sched3_t3 | 0.00 | 0.39 |
| R2 | sched3_t4 | 0.00 | 0.34 |
| R2 | sched3_t5 | 0.00 | 0.30 |
| R2 | sched3_t6 | 0.00 | 0.37 |
| R2 | sched3_t7 | 0.00 | 0.35 |
| R2 | sched3_t8 | 0.00 | 0.36 |
| R2 | sched3_t9 | 0.00 | 0.30 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.36 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.28 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.25 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.32 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.36 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.33 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.37 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.37 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.34 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.32 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.02 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.48 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.32 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.37 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.28 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.25 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.32 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.36 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.35 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.26 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.32 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.36 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.41 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.37 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.17* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | +0.03 / -0.05 / -0.08* |
| schedule_replay | ppo_res_lstm | -0.01 / +0.03 / +0.01 |
| discovery | ppo_res_e10 | +0.03 / -0.06 / -0.08* |
| discovery | ppo_res_lstm | -0.01 / +0.03 / +0.01 |
| feedback_det | ppo_res_e10 | -0.01 / +0.06 / +0.09* |
| feedback_det | ppo_res_lstm | +0.03 / +0.01 / -0.01 |
| feedback_sampled | ppo_res_e10 | -0.06 / -0.02 / -0.00 |
| feedback_sampled | ppo_res_lstm | -0.02 / -0.04 / -0.03 |
| noise | ppo_res_e10 | -0.03 / -0.02 / +0.07* |
| noise | ppo_res_lstm | +0.03 / +0.04 / +0.02 |
| policy_mean | ppo_res_e10 | -0.01 / -1.35* / -0.81* |
| policy_mean | ppo_res_lstm | -0.02 / +0.01 / +0.01 |
| beyond_mean | ppo_res_e10 | +0.04 / +1.36* / +0.81* |
| beyond_mean | ppo_res_lstm | +0.04 / +0.03 / +0.00 |
| vs_bar_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| vs_bar_det | ppo_res_lstm | +0.02 / +0.04 / +0.00 |
| vs_bar_sampled | ppo_res_e10 | -0.05 / -0.09* / -0.02 |
| vs_bar_sampled | ppo_res_lstm | -0.00 / +0.03* / +0.01 |
| vs_best10_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| vs_best10_det | ppo_res_lstm | +0.02 / +0.04 / +0.00 |
| total_det | ppo_res_e10 | +0.19* / +0.18* / +0.18* |
| total_det | ppo_res_lstm | +0.19* / +0.21* / +0.18* |

