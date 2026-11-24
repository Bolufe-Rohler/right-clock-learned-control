# Attribution ladder

Mean R = -log10(max(error, 1e-8)) (8 = solved) and success rate per rung; gains are paired differences in mean R per training seed (3/4/5), * = 95% bootstrap interval excludes 0. Full numbers: gains.csv, arms.csv, tuned_bars.csv.

## Summary

| comparison | recipe | band | arms (cell x seed) | interval > 0 | interval < 0 |
|---|---|---|---|---|---|
| discovery | ppo_g12 | confirmation | 57 | 24 | 6 |
| discovery | ppo_g12 | confirmation_regen | 27 | 8 | 3 |
| discovery | ppo_g13 | confirmation | 57 | 23 | 14 |
| discovery | ppo_g13 | confirmation_regen | 27 | 5 | 7 |
| discovery | ppo_res_e10 | confirmation | 102 | 7 | 43 |
| discovery | ppo_res_e10 | confirmation_regen | 18 | 0 | 6 |
| discovery | ppo_res_lstm | confirmation | 102 | 6 | 26 |
| discovery | ppo_res_lstm | confirmation_regen | 18 | 0 | 6 |
| discovery | ppo_ressched_e10 | confirmation | 72 | 2 | 10 |
| discovery | ppo_ressched_e10 | confirmation_regen | 18 | 0 | 1 |
| event_clock | ppo_g13 | confirmation | 57 | 11 | 2 |
| event_clock | ppo_g13 | confirmation_regen | 27 | 4 | 1 |
| event_clock | ppo_res_e10 | confirmation | 66 | 16 | 2 |
| event_clock | ppo_res_e10 | confirmation_regen | 12 | 3 | 0 |
| event_clock | ppo_res_lstm | confirmation | 66 | 20 | 2 |
| event_clock | ppo_res_lstm | confirmation_regen | 12 | 4 | 1 |
| event_clock | ppo_ressched_e10 | confirmation | 66 | 17 | 3 |
| event_clock | ppo_ressched_e10 | confirmation_regen | 12 | 2 | 0 |
| feedback_det | ppo_g12 | confirmation | 57 | 5 | 2 |
| feedback_det | ppo_g12 | confirmation_regen | 27 | 5 | 1 |
| feedback_det | ppo_g13 | confirmation | 57 | 13 | 4 |
| feedback_det | ppo_g13 | confirmation_regen | 27 | 5 | 0 |
| feedback_det | ppo_res_e10 | confirmation | 102 | 27 | 2 |
| feedback_det | ppo_res_e10 | confirmation_regen | 18 | 6 | 0 |
| feedback_det | ppo_res_lstm | confirmation | 102 | 24 | 1 |
| feedback_det | ppo_res_lstm | confirmation_regen | 18 | 2 | 0 |
| feedback_det | ppo_ressched_e10 | confirmation | 72 | 25 | 1 |
| feedback_det | ppo_ressched_e10 | confirmation_regen | 18 | 1 | 0 |
| feedback_event_det | ppo_g13 | confirmation | 57 | 4 | 2 |
| feedback_event_det | ppo_g13 | confirmation_regen | 27 | 3 | 1 |
| feedback_event_det | ppo_res_e10 | confirmation | 66 | 11 | 1 |
| feedback_event_det | ppo_res_e10 | confirmation_regen | 12 | 0 | 0 |
| feedback_event_det | ppo_res_lstm | confirmation | 66 | 11 | 2 |
| feedback_event_det | ppo_res_lstm | confirmation_regen | 12 | 2 | 1 |
| feedback_event_det | ppo_ressched_e10 | confirmation | 66 | 12 | 4 |
| feedback_event_det | ppo_ressched_e10 | confirmation_regen | 12 | 0 | 1 |
| feedback_sampled | ppo_g12 | confirmation | 57 | 3 | 4 |
| feedback_sampled | ppo_g12 | confirmation_regen | 27 | 3 | 0 |
| feedback_sampled | ppo_g13 | confirmation | 57 | 9 | 1 |
| feedback_sampled | ppo_g13 | confirmation_regen | 27 | 2 | 0 |
| feedback_sampled | ppo_res_e10 | confirmation | 102 | 35 | 3 |
| feedback_sampled | ppo_res_e10 | confirmation_regen | 18 | 5 | 1 |
| feedback_sampled | ppo_res_lstm | confirmation | 102 | 23 | 2 |
| feedback_sampled | ppo_res_lstm | confirmation_regen | 18 | 4 | 1 |
| feedback_sampled | ppo_ressched_e10 | confirmation | 72 | 29 | 1 |
| feedback_sampled | ppo_ressched_e10 | confirmation_regen | 18 | 2 | 0 |
| partial_in_det | ppo_g13 | confirmation | 57 | 5 | 1 |
| partial_in_det | ppo_g13 | confirmation_regen | 27 | 2 | 0 |
| partial_in_det | ppo_res_e10 | confirmation | 66 | 21 | 1 |
| partial_in_det | ppo_res_e10 | confirmation_regen | 12 | 2 | 0 |
| partial_in_det | ppo_res_lstm | confirmation | 66 | 20 | 0 |
| partial_in_det | ppo_res_lstm | confirmation_regen | 12 | 0 | 1 |
| partial_in_det | ppo_ressched_e10 | confirmation | 66 | 19 | 0 |
| partial_in_det | ppo_ressched_e10 | confirmation_regen | 12 | 0 | 1 |
| partial_in_event_det | ppo_g13 | confirmation | 57 | 3 | 0 |
| partial_in_event_det | ppo_g13 | confirmation_regen | 27 | 2 | 1 |
| partial_in_event_det | ppo_res_e10 | confirmation | 66 | 11 | 0 |
| partial_in_event_det | ppo_res_e10 | confirmation_regen | 12 | 0 | 1 |
| partial_in_event_det | ppo_res_lstm | confirmation | 66 | 13 | 4 |
| partial_in_event_det | ppo_res_lstm | confirmation_regen | 12 | 0 | 1 |
| partial_in_event_det | ppo_ressched_e10 | confirmation | 66 | 14 | 3 |
| partial_in_event_det | ppo_ressched_e10 | confirmation_regen | 12 | 1 | 1 |
| partial_in_sampled | ppo_g13 | confirmation | 57 | 6 | 1 |
| partial_in_sampled | ppo_g13 | confirmation_regen | 27 | 2 | 0 |
| partial_in_sampled | ppo_res_e10 | confirmation | 66 | 21 | 3 |
| partial_in_sampled | ppo_res_e10 | confirmation_regen | 12 | 4 | 0 |
| partial_in_sampled | ppo_res_lstm | confirmation | 66 | 23 | 0 |
| partial_in_sampled | ppo_res_lstm | confirmation_regen | 12 | 3 | 0 |
| partial_in_sampled | ppo_ressched_e10 | confirmation | 66 | 19 | 2 |
| partial_in_sampled | ppo_ressched_e10 | confirmation_regen | 12 | 1 | 0 |
| partial_rs_det | ppo_g13 | confirmation | 57 | 12 | 2 |
| partial_rs_det | ppo_g13 | confirmation_regen | 27 | 6 | 0 |
| partial_rs_det | ppo_res_e10 | confirmation | 66 | 13 | 2 |
| partial_rs_det | ppo_res_e10 | confirmation_regen | 12 | 2 | 1 |
| partial_rs_det | ppo_res_lstm | confirmation | 66 | 11 | 1 |
| partial_rs_det | ppo_res_lstm | confirmation_regen | 12 | 1 | 0 |
| partial_rs_det | ppo_ressched_e10 | confirmation | 66 | 9 | 0 |
| partial_rs_det | ppo_ressched_e10 | confirmation_regen | 12 | 1 | 0 |
| partial_rs_event_det | ppo_g13 | confirmation | 57 | 2 | 2 |
| partial_rs_event_det | ppo_g13 | confirmation_regen | 27 | 2 | 0 |
| partial_rs_event_det | ppo_res_e10 | confirmation | 66 | 13 | 2 |
| partial_rs_event_det | ppo_res_e10 | confirmation_regen | 12 | 0 | 0 |
| partial_rs_event_det | ppo_res_lstm | confirmation | 66 | 11 | 2 |
| partial_rs_event_det | ppo_res_lstm | confirmation_regen | 12 | 1 | 0 |
| partial_rs_event_det | ppo_ressched_e10 | confirmation | 66 | 12 | 1 |
| partial_rs_event_det | ppo_ressched_e10 | confirmation_regen | 12 | 3 | 1 |
| partial_rs_sampled | ppo_g13 | confirmation | 57 | 11 | 2 |
| partial_rs_sampled | ppo_g13 | confirmation_regen | 27 | 1 | 1 |
| partial_rs_sampled | ppo_res_e10 | confirmation | 66 | 19 | 1 |
| partial_rs_sampled | ppo_res_e10 | confirmation_regen | 12 | 3 | 1 |
| partial_rs_sampled | ppo_res_lstm | confirmation | 66 | 11 | 0 |
| partial_rs_sampled | ppo_res_lstm | confirmation_regen | 12 | 0 | 0 |
| partial_rs_sampled | ppo_ressched_e10 | confirmation | 66 | 12 | 0 |
| partial_rs_sampled | ppo_ressched_e10 | confirmation_regen | 12 | 0 | 0 |
| vs_bar_det | ppo_g12 | confirmation | 57 | 24 | 6 |
| vs_bar_det | ppo_g12 | confirmation_regen | 27 | 12 | 2 |
| vs_bar_det | ppo_g13 | confirmation | 57 | 25 | 4 |
| vs_bar_det | ppo_g13 | confirmation_regen | 27 | 8 | 2 |
| vs_bar_det | ppo_res_e10 | confirmation | 102 | 23 | 33 |
| vs_bar_det | ppo_res_e10 | confirmation_regen | 18 | 1 | 4 |
| vs_bar_det | ppo_res_lstm | confirmation | 102 | 18 | 15 |
| vs_bar_det | ppo_res_lstm | confirmation_regen | 18 | 0 | 4 |
| vs_bar_det | ppo_ressched_e10 | confirmation | 72 | 17 | 1 |
| vs_bar_det | ppo_ressched_e10 | confirmation_regen | 18 | 1 | 0 |
| vs_schedule_det | ppo_g12 | confirmation | 57 | 25 | 6 |
| vs_schedule_det | ppo_g12 | confirmation_regen | 27 | 12 | 3 |
| vs_schedule_det | ppo_g13 | confirmation | 57 | 24 | 4 |
| vs_schedule_det | ppo_g13 | confirmation_regen | 27 | 9 | 2 |
| vs_schedule_det | ppo_res_e10 | confirmation | 102 | 16 | 33 |
| vs_schedule_det | ppo_res_e10 | confirmation_regen | 18 | 1 | 4 |
| vs_schedule_det | ppo_res_lstm | confirmation | 102 | 15 | 15 |
| vs_schedule_det | ppo_res_lstm | confirmation_regen | 18 | 0 | 4 |
| vs_schedule_det | ppo_ressched_e10 | confirmation | 72 | 15 | 1 |
| vs_schedule_det | ppo_ressched_e10 | confirmation_regen | 18 | 1 | 0 |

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
| vs_schedule_det | ppo_g12 | +2.18* / +1.87* / +1.79* |
| vs_schedule_sampled | ppo_g12 | +1.62* / +1.23* / +1.53* |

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
| vs_schedule_det | ppo_g12 | +0.60* / +0.07 / +0.67* |
| vs_schedule_sampled | ppo_g12 | +0.32 / -0.05 / +0.46 |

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
| vs_schedule_det | ppo_g12 | +0.01 / +0.00 / +0.07* |
| vs_schedule_sampled | ppo_g12 | -0.01 / +0.02 / +0.01 |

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
| vs_schedule_det | ppo_g12 | +0.19* / +0.17 / +0.06 |
| vs_schedule_sampled | ppo_g12 | +0.16 / +0.04 / +0.05 |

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
| vs_schedule_det | ppo_g12 | +0.15* / +0.11* / +0.08* |
| vs_schedule_sampled | ppo_g12 | +0.12* / +0.10* / +0.08* |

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
| vs_schedule_det | ppo_g12 | +0.01 / +0.04* / +0.02 |
| vs_schedule_sampled | ppo_g12 | -0.00 / +0.06* / +0.04* |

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
| vs_schedule_det | ppo_g12 | -0.77 / -2.60* / -2.25* |
| vs_schedule_sampled | ppo_g12 | -1.63* / -2.08* / -2.26* |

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
| vs_schedule_det | ppo_g12 | +0.17 / -0.31* / -0.10 |
| vs_schedule_sampled | ppo_g12 | +0.02 / -0.31* / -0.04 |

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
| vs_schedule_det | ppo_g12 | -0.07 / +0.18 / +0.10 |
| vs_schedule_sampled | ppo_g12 | +0.08 / +0.34 / +0.49 |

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
| vs_schedule_det | ppo_g12 | +0.19* / +0.26* / +0.23* |
| vs_schedule_sampled | ppo_g12 | +0.15* / +0.23* / +0.19* |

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
| vs_schedule_det | ppo_g12 | +0.42 / +0.47 / +0.41 |
| vs_schedule_sampled | ppo_g12 | -0.04 / +0.26 / +0.74* |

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
| vs_schedule_det | ppo_g12 | +0.48 / +0.06 / +0.72* |
| vs_schedule_sampled | ppo_g12 | +0.23 / +0.27 / +0.62* |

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
| vs_schedule_det | ppo_g12 | +1.48* / +2.01* / +1.21 |
| vs_schedule_sampled | ppo_g12 | +1.61* / +2.02* / +1.20 |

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
| vs_schedule_det | ppo_g12 | +1.14* / +0.98* / +0.89* |
| vs_schedule_sampled | ppo_g12 | +0.97* / +1.06* / +0.66 |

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
| vs_schedule_det | ppo_g12 | +0.23* / +0.12* / +0.20* |
| vs_schedule_sampled | ppo_g12 | +0.21* / +0.22* / +0.17* |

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
| vs_schedule_det | ppo_g12 | +0.16* / +0.20* / +0.24* |
| vs_schedule_sampled | ppo_g12 | +0.11* / +0.15* / +0.07 |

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
| vs_schedule_det | ppo_g12 | -0.41* / +0.77* / +0.88* |
| vs_schedule_sampled | ppo_g12 | -0.13 / +0.76* / +0.60* |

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
| vs_schedule_det | ppo_g12 | -0.28* / +0.69* / +1.05* |
| vs_schedule_sampled | ppo_g12 | -0.09 / +0.74* / +0.87* |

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
| vs_schedule_det | ppo_g12 | +0.72* / +0.59* / +0.29* |
| vs_schedule_sampled | ppo_g12 | +0.62* / +0.60* / +0.28* |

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
| vs_schedule_det | ppo_g12 | +0.53* / +0.34* / +0.13 |
| vs_schedule_sampled | ppo_g12 | +0.61* / +0.34* / +0.15 |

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
| vs_schedule_det | ppo_g12 | +0.00 / -0.00 / -0.00 |
| vs_schedule_sampled | ppo_g12 | +0.00 / -0.00 / -0.00 |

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
| vs_schedule_det | ppo_g12 | -0.00 / -0.00 / -0.00 |
| vs_schedule_sampled | ppo_g12 | -0.00 / -0.00 / -0.00 |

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
| vs_schedule_det | ppo_g12 | +0.00* / -0.00* / +0.00 |
| vs_schedule_sampled | ppo_g12 | +0.00* / -0.00* / +0.00 |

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
| vs_schedule_det | ppo_g12 | +0.02 / -0.01 / +0.03* |
| vs_schedule_sampled | ppo_g12 | +0.04* / +0.00 / +0.02 |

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
| vs_schedule_det | ppo_g12 | -0.30 / -0.36* / +0.34 |
| vs_schedule_sampled | ppo_g12 | -0.12 / -0.18 / +0.52 |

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
| vs_schedule_det | ppo_g12 | -0.17 / -1.18* / -0.27 |
| vs_schedule_sampled | ppo_g12 | -0.19 / -0.89* / +0.26 |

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
| vs_schedule_det | ppo_g12 | +0.00 / +0.00 / +0.00 |
| vs_schedule_sampled | ppo_g12 | +0.00 / +0.00 / -0.00 |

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
| vs_schedule_det | ppo_g12 | +0.00 / -0.00 / -0.00* |
| vs_schedule_sampled | ppo_g12 | -0.00 / -0.00 / -0.00 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.99 | 7.92 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.94 | 7.52 |
| R4det | ppo_ressched_e10_s4_tf | 0.99 | 7.92 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.95 | 7.67 |
| R4det | ppo_ressched_e10_s5_tf | 0.95 | 7.60 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.91 | 7.51 |
| PRin | prin_ppo_res_e10_s3_tf | 0.49 | 4.89 |
| PRin | prin_ppo_res_e10_s4_tf | 0.71 | 5.95 |
| PRin | prin_ppo_res_e10_s5_tf | 0.36 | 5.36 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.79 | 6.45 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.96 | 7.68 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.89 | 7.12 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.95 | 7.64 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.98 | 7.84 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.96 | 7.75 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.51 | 5.54 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.48 | 5.61 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.47 | 6.16 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.96 | 7.68 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.94 | 7.63 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.88 | 7.35 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.80 | 7.34 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.97 | 7.80 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.94 | 7.52 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.40 | 4.41 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.60 | 6.17 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.27 | 4.84 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.77 | 6.22 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.84 | 6.92 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.73 | 6.03 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.88 | 7.04 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.96 | 7.82 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.91 | 7.28 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.49 | 5.26 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.64 | 5.99 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.16 | 4.54 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.84 | 6.71 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.91 | 7.35 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.91 | 7.28 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.92 | 7.35 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.99 | 7.92 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.75 | 6.21 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.31 | 3.18 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.25 | 5.56 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.46 | 5.74 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.86 | 6.87 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.98 | 7.84 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.89 | 7.28 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.94 | 7.82 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.94 | 7.58 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.91 | 7.28 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.31 | 4.50 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.30 | 4.79 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.14 | 4.76 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.84 | 6.71 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.82 | 6.79 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.79 | 6.45 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.84 | 7.17 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.89 | 7.26 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.70 | 6.03 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.64 | 5.93 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.41 | 5.62 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.51 | 6.45 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.95 | 7.68 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.89 | 7.55 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.88 | 7.33 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.97 | 7.76 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.89 | 7.55 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.86 | 7.35 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 2.26 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.28 | 2.16 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.01 | 3.21 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.54 | 4.32 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 2.69 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.24 | 2.21 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.15 | 0.96 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.39 | 3.12 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | 1.05 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.32 | 3.04 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.67 | 5.66 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.26 | 5.01 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.80 | 6.47 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.89 | 7.20 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.91 | 7.28 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.91 | 7.35 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.97 | 7.76 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.54 | 6.30 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.38 | 4.26 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.40 | 4.93 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.13 | 3.39 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.73 | 6.23 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.78 | 6.90 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.77 | 6.57 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.86 | 6.93 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.84 | 6.83 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.60 | 6.08 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.94* |
| schedule_tuned | - | +2.87* |
| schedule_replay | ppo_res_e10 | -1.68* / +0.94 / +0.29 |
| schedule_replay | ppo_res_lstm | +1.75* / +2.48* / +2.55* |
| schedule_replay | ppo_ressched_e10 | +2.63* / +3.04* / +1.58* |
| discovery | ppo_res_e10 | -4.56* / -1.94* / -2.58* |
| discovery | ppo_res_lstm | -1.13* / -0.40 / -0.32 |
| discovery | ppo_ressched_e10 | -0.25 / +0.16 / -1.30* |
| feedback_det | ppo_res_e10 | +3.78* / +1.08* / +1.17* |
| feedback_det | ppo_res_lstm | +0.28 / +0.56* / +0.40 |
| feedback_det | ppo_ressched_e10 | +0.57* / +0.16 / +1.30* |
| feedback_sampled | ppo_res_e10 | +2.80* / +1.29* / +2.49* |
| feedback_sampled | ppo_res_lstm | +0.78 / +0.65* / +0.77* |
| feedback_sampled | ppo_ressched_e10 | +0.59* / +0.84* / +1.43* |
| noise | ppo_res_e10 | +1.22* / -0.73 / -1.62* |
| noise | ppo_res_lstm | -0.24 / -0.30 / -0.71 |
| noise | ppo_ressched_e10 | -0.42 / -0.93* / -0.22 |
| policy_mean | ppo_res_e10 | -2.47* / -2.56* / -1.52* |
| policy_mean | ppo_res_lstm | -0.40 / -2.03* / -2.51* |
| policy_mean | ppo_ressched_e10 | -3.76* / -1.61* / -3.67* |
| beyond_mean | ppo_res_e10 | +4.56* / +4.58* / +2.98* |
| beyond_mean | ppo_res_lstm | +2.42* / +5.06* / +5.46* |
| beyond_mean | ppo_ressched_e10 | +6.96* / +4.80* / +6.55* |
| vs_bar_det | ppo_res_e10 | -0.78* / -0.86* / -1.42* |
| vs_bar_det | ppo_res_lstm | -0.85* / +0.16 / +0.08 |
| vs_bar_det | ppo_ressched_e10 | +0.32 / +0.32 / +0.00 |
| vs_bar_sampled | ppo_res_e10 | -0.54 / -1.38* / -1.71* |
| vs_bar_sampled | ppo_res_lstm | -0.59* / -0.05 / -0.25 |
| vs_bar_sampled | ppo_ressched_e10 | -0.08 / +0.07 / -0.08 |
| vs_best10_det | ppo_res_e10 | -0.78* / -0.86* / -1.42* |
| vs_best10_det | ppo_res_lstm | -0.85* / +0.16 / +0.08 |
| vs_best10_det | ppo_ressched_e10 | +0.32 / +0.32 / +0.00 |
| total_det | ppo_res_e10 | +6.04* / +5.96* / +5.40* |
| total_det | ppo_res_lstm | +5.97* / +6.98* / +6.89* |
| total_det | ppo_ressched_e10 | +7.14* / +7.14* / +6.82* |
| partial_in_det | ppo_res_e10 | +1.93* / +0.79 / +0.82 |
| partial_in_det | ppo_res_lstm | +0.29 / +0.08 / +0.56 |
| partial_in_det | ppo_ressched_e10 | +0.28 / +0.08 / -0.15 |
| partial_rs_det | ppo_res_e10 | +1.55* / +0.74 / +1.64* |
| partial_rs_det | ppo_res_lstm | +0.03 / +0.40 / +0.40 |
| partial_rs_det | ppo_ressched_e10 | +0.57* / -0.00 / +1.39* |
| partial_in_sampled | ppo_res_e10 | +2.64* / +0.05 / +1.05* |
| partial_in_sampled | ppo_res_lstm | +0.79* / +0.63* / +1.32* |
| partial_in_sampled | ppo_ressched_e10 | +0.48 / -0.15 / +0.24 |
| partial_rs_sampled | ppo_res_e10 | +2.55* / +1.43* / +1.13* |
| partial_rs_sampled | ppo_res_lstm | +0.30 / +0.76* / +0.89* |
| partial_rs_sampled | ppo_ressched_e10 | +0.35 / +0.41 / +1.49* |
| vs_schedule_det | ppo_res_e10 | -0.78* / -0.86* / -1.42* |
| vs_schedule_det | ppo_res_lstm | -0.85* / +0.16 / +0.08 |
| vs_schedule_det | ppo_ressched_e10 | +0.32 / +0.32 / +0.00 |
| vs_schedule_sampled | ppo_res_e10 | -0.54 / -1.38* / -1.71* |
| vs_schedule_sampled | ppo_res_lstm | -0.59* / -0.05 / -0.25 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.08 / +0.07 / -0.08 |
| event_clock | ppo_res_e10 | +2.89* / -0.04 / +1.43* |
| event_clock | ppo_res_lstm | +1.21* / +0.35 / +0.05 |
| event_clock | ppo_ressched_e10 | +0.41 / -0.21 / +1.06* |
| feedback_event_det | ppo_res_e10 | +0.89* / +1.11* / -0.26 |
| feedback_event_det | ppo_res_lstm | -0.93* / +0.21 / +0.34 |
| feedback_event_det | ppo_ressched_e10 | +0.16 / +0.37* / +0.25 |
| partial_in_event_det | ppo_res_e10 | +1.28* / +1.13* / +0.02 |
| partial_in_event_det | ppo_res_lstm | -0.94* / +0.13 / +0.32 |
| partial_in_event_det | ppo_ressched_e10 | +0.58* / +0.12 / +0.08 |
| partial_rs_event_det | ppo_res_e10 | +3.63* / +1.18* / +0.44 |
| partial_rs_event_det | ppo_res_lstm | -0.12 / -0.08 / +0.40 |
| partial_rs_event_det | ppo_ressched_e10 | +0.10 / +0.34 / +0.32 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.61 | 7.33 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.55 | 7.10 |
| R4det | ppo_ressched_e10_s4_tf | 0.54 | 7.24 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.57 | 7.04 |
| R4det | ppo_ressched_e10_s5_tf | 0.68 | 7.36 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.71 | 7.36 |
| PRin | prin_ppo_res_e10_s3_tf | 0.60 | 6.24 |
| PRin | prin_ppo_res_e10_s4_tf | 0.75 | 6.82 |
| PRin | prin_ppo_res_e10_s5_tf | 0.73 | 6.89 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.68 | 6.45 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.71 | 6.64 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.56 | 6.00 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.65 | 7.07 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.76 | 6.92 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.61 | 6.73 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.86 | 7.36 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.83 | 7.21 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.83 | 7.33 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.83 | 7.14 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.82 | 7.12 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.77 | 6.93 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.67 | 7.30 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.81 | 7.29 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.94 | 7.88 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.75 | 6.85 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.70 | 6.83 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.70 | 6.61 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.79 | 7.03 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.67 | 6.58 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.73 | 6.96 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.60 | 6.84 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.69 | 6.64 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.58 | 6.54 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.75 | 6.65 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.69 | 6.50 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.78 | 6.91 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.76 | 6.69 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.86 | 7.36 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.82 | 7.20 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.58 | 6.96 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.63 | 7.17 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.75 | 7.42 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.85 | 7.29 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.83 | 7.16 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.85 | 7.26 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.83 | 7.22 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.77 | 6.91 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.80 | 7.21 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.66 | 7.21 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.66 | 7.49 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.67 | 7.03 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.89 | 7.45 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.76 | 7.00 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.79 | 7.01 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.77 | 6.93 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.79 | 7.17 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.76 | 7.09 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.53 | 7.01 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.58 | 7.16 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.69 | 7.24 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.86 | 7.36 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.85 | 7.26 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.83 | 7.33 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.82 | 7.07 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.84 | 7.30 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.77 | 6.93 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.68 | 7.35 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.79 | 7.24 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.94 | 7.91 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.60 | 5.76 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.65 | 6.43 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.64 | 6.41 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.67 | 6.50 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.69 | 6.74 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.64 | 6.34 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.74 | 6.74 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.68 | 6.42 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.71 | 6.88 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.81 | 7.05 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.69 | 6.53 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.67 | 6.72 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.67 | 6.28 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.75 | 6.84 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.66 | 6.32 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.61 | 6.76 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.77 | 6.92 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.62 | 6.86 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.75 | 6.86 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.65 | 6.54 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.78 | 7.11 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.71 | 6.59 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.72 | 6.74 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.76 | 6.99 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.54 | 6.41 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.64 | 6.80 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.59 | 6.49 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.95* |
| schedule_tuned | - | -0.06 |
| schedule_replay | ppo_res_e10 | +0.02 / -0.50 / -0.31 |
| schedule_replay | ppo_res_lstm | -0.75* / -0.20 / -0.72* |
| schedule_replay | ppo_ressched_e10 | -0.28 / -0.11 / -0.18 |
| discovery | ppo_res_e10 | +0.08 / -0.44 / -0.25 |
| discovery | ppo_res_lstm | -0.69* / -0.14 / -0.66* |
| discovery | ppo_ressched_e10 | -0.22 / -0.05 / -0.12 |
| feedback_det | ppo_res_e10 | +0.16 / +0.47 / +0.89* |
| feedback_det | ppo_res_lstm | +1.01* / +0.54* / +0.51 |
| feedback_det | ppo_ressched_e10 | +0.57* / +0.32 / +0.50* |
| feedback_sampled | ppo_res_e10 | +0.61* / +0.63 / +0.31 |
| feedback_sampled | ppo_res_lstm | +0.75* / +0.21 / +0.34 |
| feedback_sampled | ppo_ressched_e10 | +0.69* / +0.24 / +0.87* |
| noise | ppo_res_e10 | -0.19 / +0.01 / +0.39 |
| noise | ppo_res_lstm | +0.31 / -0.10 / +0.67* |
| noise | ppo_ressched_e10 | -0.34 / -0.12 / -0.37 |
| policy_mean | ppo_res_e10 | -1.27* / -0.60 / -0.62* |
| policy_mean | ppo_res_lstm | -0.54 / -0.30 / -0.69 |
| policy_mean | ppo_ressched_e10 | -0.30 / -0.62 / -0.16 |
| beyond_mean | ppo_res_e10 | +1.45* / +0.57 / +1.20* |
| beyond_mean | ppo_res_lstm | +0.80* / +0.64* / +0.49 |
| beyond_mean | ppo_ressched_e10 | +0.59* / +0.82* / +0.48 |
| vs_bar_det | ppo_res_e10 | +0.24 / +0.03 / +0.64* |
| vs_bar_det | ppo_res_lstm | +0.32 / +0.40 / -0.15 |
| vs_bar_det | ppo_ressched_e10 | +0.35 / +0.26 / +0.39 |
| vs_bar_sampled | ppo_res_e10 | +0.49 / +0.20 / +0.45 |
| vs_bar_sampled | ppo_res_lstm | +0.36 / -0.03 / +0.35 |
| vs_bar_sampled | ppo_ressched_e10 | +0.13 / +0.07 / +0.38 |
| vs_best10_det | ppo_res_e10 | +0.45 / +0.24 / +0.85* |
| vs_best10_det | ppo_res_lstm | +0.53* / +0.61* / +0.07 |
| vs_best10_det | ppo_ressched_e10 | +0.57* / +0.47 / +0.60* |
| total_det | ppo_res_e10 | +4.12* / +3.92* / +4.53* |
| total_det | ppo_res_lstm | +4.21* / +4.29* / +3.74* |
| total_det | ppo_ressched_e10 | +4.24* / +4.15* / +4.27* |
| partial_in_det | ppo_res_e10 | +0.97* / +0.19 / +0.72* |
| partial_in_det | ppo_res_lstm | +0.85* / +0.73* / +0.83* |
| partial_in_det | ppo_ressched_e10 | +0.26 / +0.32 / +0.63* |
| partial_rs_det | ppo_res_e10 | +0.56 / +0.50 / +0.70* |
| partial_rs_det | ppo_res_lstm | +0.60 / +0.02 / -0.37 |
| partial_rs_det | ppo_ressched_e10 | +0.37 / +0.06 / -0.06 |
| partial_in_sampled | ppo_res_e10 | +0.62* / +0.34 / +0.81* |
| partial_in_sampled | ppo_res_lstm | +0.31 / +0.36 / +0.37 |
| partial_in_sampled | ppo_ressched_e10 | +0.27 / +0.40 / +0.82* |
| partial_rs_sampled | ppo_res_e10 | +0.02 / +0.17 / +0.41* |
| partial_rs_sampled | ppo_res_lstm | +0.41 / -0.22 / +0.24 |
| partial_rs_sampled | ppo_ressched_e10 | +0.10 / -0.12 / +0.12 |
| vs_schedule_det | ppo_res_e10 | +0.24 / +0.03 / +0.64* |
| vs_schedule_det | ppo_res_lstm | +0.32 / +0.40 / -0.15 |
| vs_schedule_det | ppo_ressched_e10 | +0.35 / +0.26 / +0.39 |
| vs_schedule_sampled | ppo_res_e10 | +0.49 / +0.20 / +0.45 |
| vs_schedule_sampled | ppo_res_lstm | +0.36 / -0.03 / +0.35 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.13 / +0.07 / +0.38 |
| event_clock | ppo_res_e10 | +0.31 / +0.73* / +0.60* |
| event_clock | ppo_res_lstm | +0.79* / +0.46 / +0.61* |
| event_clock | ppo_ressched_e10 | +0.59* / +0.32 / +1.05* |
| feedback_event_det | ppo_res_e10 | -0.15 / -0.26 / +0.29 |
| feedback_event_det | ppo_res_lstm | +0.22 / +0.08 / -0.10 |
| feedback_event_det | ppo_ressched_e10 | -0.02 / -0.01 / -0.55* |
| partial_in_event_det | ppo_res_e10 | -0.15 / -0.20 / +0.29 |
| partial_in_event_det | ppo_res_lstm | +0.15 / +0.25 / -0.10 |
| partial_in_event_det | ppo_ressched_e10 | +0.03 / -0.05 / -0.52* |
| partial_rs_event_det | ppo_res_e10 | -0.08 / -0.16 / +0.36 |
| partial_rs_event_det | ppo_res_lstm | +0.07 / +0.47 / -0.38 |
| partial_rs_event_det | ppo_ressched_e10 | +0.12 / -0.26 / +0.33 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.99 | 7.96 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.98 | 7.96 |
| R4det | ppo_ressched_e10_s4_tf | 1.00 | 8.00 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.99 | 7.96 |
| R4det | ppo_ressched_e10_s5_tf | 0.99 | 7.98 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.99 | 7.96 |
| PRin | prin_ppo_res_e10_s3_tf | 0.98 | 7.95 |
| PRin | prin_ppo_res_e10_s4_tf | 0.97 | 7.92 |
| PRin | prin_ppo_res_e10_s5_tf | 1.00 | 8.00 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.99 | 7.96 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.95 | 7.81 |
| PRin | prin_ppo_res_lstm_s5_tf | 1.00 | 8.00 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.99 | 7.96 |
| PRin | prin_ppo_ressched_e10_s4_tf | 1.00 | 8.00 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.98 | 7.89 |
| PRinev | prinev_ppo_res_e10_s3_tf | 1.00 | 8.00 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.98 | 7.97 |
| PRinev | prinev_ppo_res_e10_s5_tf | 1.00 | 8.00 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.98 | 7.94 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 1.00 | 8.00 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.99 | 7.97 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.96 | 7.86 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.99 | 7.99 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.98 | 7.97 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.97 | 7.97 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.96 | 7.87 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.98 | 7.95 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.93 | 7.76 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.88 | 7.54 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.99 | 7.98 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.96 | 7.89 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.97 | 7.93 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.98 | 7.98 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.89 | 7.81 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.92 | 7.84 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.96 | 7.91 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.91 | 7.71 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.95 | 7.83 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.98 | 7.95 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.96 | 7.87 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.99 | 7.95 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.97 | 7.98 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.88 | 7.68 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.97 | 7.89 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.98 | 7.92 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.96 | 7.93 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.98 | 7.95 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 1.00 | 8.00 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 1.00 | 8.00 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 1.00 | 8.00 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.99 | 7.99 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.89 | 7.79 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.88 | 7.68 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.94 | 7.85 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.92 | 7.79 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.87 | 7.52 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.98 | 7.94 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.96 | 7.92 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.96 | 7.87 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.92 | 7.92 |
| R3ev | rpev_ppo_res_e10_s3_tf | 1.00 | 8.00 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.98 | 7.97 |
| R3ev | rpev_ppo_res_e10_s5_tf | 1.00 | 8.00 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.98 | 7.94 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 1.00 | 8.00 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 1.00 | 8.00 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.97 | 7.92 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.99 | 7.96 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.98 | 7.97 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.92 | 7.78 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.90 | 7.69 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.95 | 7.83 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.92 | 7.73 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.40 | 7.82 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.97 | 7.88 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.92 | 7.73 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.99 | 7.99 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.99 | 7.96 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.87 | 7.59 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.87 | 7.58 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.98 | 7.94 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.99 | 7.98 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.86 | 7.48 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.98 | 7.92 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.89 | 7.63 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.96 | 7.88 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.85 | 7.48 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.87 | 7.72 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.88 | 7.65 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.96 | 7.86 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.86 | 7.64 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.82 | 7.43 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.94 | 7.85 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.92 | 7.72 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.95 | 7.86 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.92 | 7.83 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.38* |
| schedule_tuned | - | +0.13* |
| schedule_replay | ppo_res_e10 | -0.28* / -0.29* / +0.07 |
| schedule_replay | ppo_res_lstm | +0.11* / -0.39* / +0.05 |
| schedule_replay | ppo_ressched_e10 | -0.24 / +0.01 / -0.39* |
| discovery | ppo_res_e10 | -0.41* / -0.42* / -0.06 |
| discovery | ppo_res_lstm | -0.02 / -0.52* / -0.08 |
| discovery | ppo_ressched_e10 | -0.37* / -0.12 / -0.52* |
| feedback_det | ppo_res_e10 | +0.41* / +0.34* / +0.06 |
| feedback_det | ppo_res_lstm | -0.01 / +0.43* / +0.02 |
| feedback_det | ppo_ressched_e10 | +0.33* / +0.12 / +0.51* |
| feedback_sampled | ppo_res_e10 | +0.28* / +0.34* / +0.13* |
| feedback_sampled | ppo_res_lstm | +0.30* / +0.55* / +0.13* |
| feedback_sampled | ppo_ressched_e10 | +0.24* / +0.10 / +0.13 |
| noise | ppo_res_e10 | +0.12 / +0.07 / -0.08 |
| noise | ppo_res_lstm | -0.35* / -0.05 / -0.07 |
| noise | ppo_ressched_e10 | +0.09 / -0.03 / +0.35* |
| policy_mean | ppo_res_e10 | -0.09 / -0.18 / -0.04 |
| policy_mean | ppo_res_lstm | -0.14 / -0.05 / +0.01 |
| policy_mean | ppo_ressched_e10 | -0.14 / +0.12* / +0.09 |
| beyond_mean | ppo_res_e10 | +0.22* / +0.23* / +0.17* |
| beyond_mean | ppo_res_lstm | +0.24* / +0.09 / +0.06 |
| beyond_mean | ppo_ressched_e10 | +0.23* / +0.01 / +0.03 |
| vs_bar_det | ppo_res_e10 | +0.00 / -0.08 / +0.00 |
| vs_bar_det | ppo_res_lstm | -0.03 / -0.09 / -0.05 |
| vs_bar_det | ppo_ressched_e10 | -0.04 / +0.00 / -0.02 |
| vs_bar_sampled | ppo_res_e10 | +0.00 / -0.01 / -0.01 |
| vs_bar_sampled | ppo_res_lstm | -0.06 / -0.03 / -0.02 |
| vs_bar_sampled | ppo_ressched_e10 | -0.04 / -0.04 / -0.04 |
| vs_best10_det | ppo_res_e10 | +0.03 / -0.04 / +0.03 |
| vs_best10_det | ppo_res_lstm | +0.00 / -0.06 / -0.02 |
| vs_best10_det | ppo_ressched_e10 | -0.01 / +0.03 / +0.02 |
| total_det | ppo_res_e10 | +2.51* / +2.43* / +2.51* |
| total_det | ppo_res_lstm | +2.48* / +2.42* / +2.46* |
| total_det | ppo_ressched_e10 | +2.47* / +2.51* / +2.50* |
| partial_in_det | ppo_res_e10 | +0.05 / +0.00 / +0.00 |
| partial_in_det | ppo_res_lstm | +0.01 / +0.09 / -0.05 |
| partial_in_det | ppo_ressched_e10 | -0.00 / +0.00 / +0.09 |
| partial_rs_det | ppo_res_e10 | +0.19* / +0.08* / +0.09* |
| partial_rs_det | ppo_res_lstm | +0.26* / +0.08 / -0.01 |
| partial_rs_det | ppo_ressched_e10 | +0.08 / +0.05 / +0.01 |
| partial_in_sampled | ppo_res_e10 | +0.03 / +0.13* / +0.04 |
| partial_in_sampled | ppo_res_lstm | +0.18* / +0.43* / +0.00 |
| partial_in_sampled | ppo_ressched_e10 | +0.07 / +0.03 / -0.02 |
| partial_rs_sampled | ppo_res_e10 | +0.21* / +0.31* / +0.14* |
| partial_rs_sampled | ppo_res_lstm | +0.15 / +0.45* / +0.04 |
| partial_rs_sampled | ppo_ressched_e10 | +0.04 / +0.09 / +0.04 |
| vs_schedule_det | ppo_res_e10 | +0.00 / -0.08 / +0.00 |
| vs_schedule_det | ppo_res_lstm | -0.03 / -0.09 / -0.05 |
| vs_schedule_det | ppo_ressched_e10 | -0.04 / +0.00 / -0.02 |
| vs_schedule_sampled | ppo_res_e10 | +0.00 / -0.01 / -0.01 |
| vs_schedule_sampled | ppo_res_lstm | -0.06 / -0.03 / -0.02 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.04 / -0.04 / -0.04 |
| event_clock | ppo_res_e10 | +0.41* / +0.39* / +0.06 |
| event_clock | ppo_res_lstm | -0.05 / +0.52* / +0.08 |
| event_clock | ppo_ressched_e10 | +0.29* / +0.07 / +0.50* |
| feedback_event_det | ppo_res_e10 | +0.00 / -0.04 / +0.00 |
| feedback_event_det | ppo_res_lstm | +0.03 / -0.09 / -0.05 |
| feedback_event_det | ppo_ressched_e10 | +0.04 / +0.04 / +0.01 |
| partial_in_event_det | ppo_res_e10 | +0.00 / -0.04 / +0.00 |
| partial_in_event_det | ppo_res_lstm | +0.03 / -0.09 / -0.02 |
| partial_in_event_det | ppo_ressched_e10 | +0.09 / +0.01 / +0.01 |
| partial_rs_event_det | ppo_res_e10 | +0.32* / +0.03 / +0.08 |
| partial_rs_event_det | ppo_res_lstm | +0.04 / -0.05 / -0.05 |
| partial_rs_event_det | ppo_ressched_e10 | -0.04 / +0.00 / -0.01 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 1.01 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 1.02 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 1.05 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 1.01 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 1.08 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 1.07 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | 0.83 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | 0.99 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | 0.95 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | 0.87 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | 0.98 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | 0.89 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | 0.91 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | 0.99 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | 0.98 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | 0.90 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | 0.94 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | 0.88 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | 1.01 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | 0.99 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | 1.03 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | 1.02 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | 1.06 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | 1.00 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | 0.89 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | 0.92 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | 0.96 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | 0.92 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | 0.93 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | 0.91 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | 0.98 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | 0.95 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | 0.99 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | 0.97 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | 0.96 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | 0.92 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | 1.03 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | 0.99 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | 0.91 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | 1.03 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | 1.05 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | 1.04 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | 0.96 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | 0.90 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | 0.91 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | 1.03 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | 0.97 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | 0.96 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | 0.98 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | 1.00 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | 0.98 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | 0.86 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | 0.93 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | 0.88 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | 0.99 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | 0.94 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | 0.93 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | 0.97 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | 1.03 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | 1.07 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | 0.92 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | 0.95 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | 0.88 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | 1.02 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | 0.97 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | 1.04 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | 1.01 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | 1.00 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | 1.03 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.86 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.92 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.99 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.91 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.93 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.72 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | 0.74 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | 0.77 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | 0.74 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.84 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.98 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.95 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.88 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 1.00 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.93 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | 0.97 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 1.03 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 0.98 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.94 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.94 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.91 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.98 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 1.00 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.93 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 1.03 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.48* |
| schedule_tuned | - | +0.15* |
| schedule_replay | ppo_res_e10 | -0.03 / +0.11* / +0.09* |
| schedule_replay | ppo_res_lstm | +0.01 / +0.13* / +0.06 |
| schedule_replay | ppo_ressched_e10 | +0.10* / +0.16* / +0.11* |
| discovery | ppo_res_e10 | -0.18* / -0.04 / -0.06 |
| discovery | ppo_res_lstm | -0.14* / -0.02 / -0.09 |
| discovery | ppo_ressched_e10 | -0.05 / +0.01 / -0.04 |
| feedback_det | ppo_res_e10 | +0.08* / -0.06 / +0.01 |
| feedback_det | ppo_res_lstm | +0.18* / -0.05 / +0.08 |
| feedback_det | ppo_ressched_e10 | +0.05 / +0.02 / +0.10* |
| feedback_sampled | ppo_res_e10 | +0.00 / -0.02 / +0.02 |
| feedback_sampled | ppo_res_lstm | +0.10 / -0.05 / +0.06 |
| feedback_sampled | ppo_ressched_e10 | +0.02 / +0.09 / +0.04 |
| noise | ppo_res_e10 | +0.06 / -0.05 / -0.01 |
| noise | ppo_res_lstm | +0.03 / -0.02 / -0.03 |
| noise | ppo_ressched_e10 | +0.03 / -0.11* / +0.06 |
| policy_mean | ppo_res_e10 | -0.01 / +0.05 / +0.12* |
| policy_mean | ppo_res_lstm | +0.04 / +0.06 / -0.15* |
| policy_mean | ppo_ressched_e10 | -0.13* / -0.10* / -0.13* |
| beyond_mean | ppo_res_e10 | +0.05 / +0.00 / -0.03 |
| beyond_mean | ppo_res_lstm | +0.15* / +0.02 / +0.28* |
| beyond_mean | ppo_ressched_e10 | +0.27* / +0.28* / +0.34* |
| vs_bar_det | ppo_res_e10 | -0.11* / -0.10* / -0.06 |
| vs_bar_det | ppo_res_lstm | +0.04 / -0.07 / -0.01 |
| vs_bar_det | ppo_ressched_e10 | -0.01 / +0.03 / +0.06 |
| vs_bar_sampled | ppo_res_e10 | -0.13* / -0.10* / -0.06 |
| vs_bar_sampled | ppo_res_lstm | -0.02 / -0.08 / -0.06 |
| vs_bar_sampled | ppo_ressched_e10 | -0.00 / -0.01 / +0.05 |
| vs_best10_det | ppo_res_e10 | -0.11* / -0.10* / -0.06 |
| vs_best10_det | ppo_res_lstm | +0.04 / -0.07 / -0.01 |
| vs_best10_det | ppo_ressched_e10 | -0.01 / +0.03 / +0.06 |
| total_det | ppo_res_e10 | +0.52* / +0.53* / +0.57* |
| total_det | ppo_res_lstm | +0.67* / +0.56* / +0.62* |
| total_det | ppo_ressched_e10 | +0.63* / +0.67* / +0.69* |
| partial_in_det | ppo_res_e10 | +0.08* / -0.07 / +0.01 |
| partial_in_det | ppo_res_lstm | +0.19* / -0.03 / +0.11* |
| partial_in_det | ppo_ressched_e10 | +0.10* / +0.06 / +0.10* |
| partial_rs_det | ppo_res_e10 | -0.06 / -0.04 / +0.04 |
| partial_rs_det | ppo_res_lstm | +0.03 / -0.04 / +0.10* |
| partial_rs_det | ppo_ressched_e10 | -0.02 / +0.00 / +0.04 |
| partial_in_sampled | ppo_res_e10 | -0.00 / -0.00 / +0.00 |
| partial_in_sampled | ppo_res_lstm | +0.09* / +0.01 / +0.05 |
| partial_in_sampled | ppo_ressched_e10 | +0.04 / +0.06 / +0.08* |
| partial_rs_sampled | ppo_res_e10 | +0.03 / -0.02 / +0.08* |
| partial_rs_sampled | ppo_res_lstm | +0.01 / -0.00 / +0.03 |
| partial_rs_sampled | ppo_ressched_e10 | +0.05 / -0.02 / +0.00 |
| vs_schedule_det | ppo_res_e10 | -0.11* / -0.10* / -0.06 |
| vs_schedule_det | ppo_res_lstm | +0.04 / -0.07 / -0.01 |
| vs_schedule_det | ppo_ressched_e10 | -0.01 / +0.03 / +0.06 |
| vs_schedule_sampled | ppo_res_e10 | -0.13* / -0.10* / -0.06 |
| vs_schedule_sampled | ppo_res_lstm | -0.02 / -0.08 / -0.06 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.00 / -0.01 / +0.05 |
| event_clock | ppo_res_e10 | +0.08* / -0.03 / -0.08* |
| event_clock | ppo_res_lstm | +0.14* / -0.03 / +0.11* |
| event_clock | ppo_ressched_e10 | +0.05 / -0.04 / +0.06 |
| feedback_event_det | ppo_res_e10 | -0.01 / -0.03 / +0.08* |
| feedback_event_det | ppo_res_lstm | +0.04 / -0.02 / -0.04 |
| feedback_event_det | ppo_ressched_e10 | +0.00 / +0.06 / +0.05 |
| partial_in_event_det | ppo_res_e10 | +0.01 / -0.02 / +0.08* |
| partial_in_event_det | ppo_res_lstm | +0.04 / -0.04 / -0.02 |
| partial_in_event_det | ppo_ressched_e10 | -0.01 / -0.00 / +0.07 |
| partial_rs_event_det | ppo_res_e10 | -0.05 / +0.02 / +0.05 |
| partial_rs_event_det | ppo_res_lstm | +0.03 / -0.03 / +0.04 |
| partial_rs_event_det | ppo_ressched_e10 | +0.03 / +0.06 / +0.10* |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 0.39 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 0.35 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 0.37 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 0.30 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 0.25 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 0.24 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | -0.05 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | -0.03 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | 0.01 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | 0.02 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | 0.05 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | 0.05 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | 0.11 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | 0.04 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | 0.03 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | -0.00 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | 0.04 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | 0.01 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | 0.14 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | 0.05 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | 0.05 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | 0.10 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | 0.03 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | 0.03 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | -0.07 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -0.07 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -0.07 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | -0.04 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | -0.03 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -0.02 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | -0.01 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | -0.03 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | -0.04 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | 0.31 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | 0.36 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | 0.30 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | 0.24 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | 0.31 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | 0.12 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | 0.38 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | 0.37 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | 0.22 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | 0.30 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | 0.42 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | 0.28 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | 0.10 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | 0.31 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | -0.04 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | 0.05 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | -0.03 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | -0.11 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | 0.30 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | 0.25 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | 0.22 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | 0.15 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | 0.32 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | 0.17 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | 0.34 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | 0.29 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | 0.25 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | 0.00 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | 0.04 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | 0.01 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | 0.15 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | 0.07 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | 0.06 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | 0.09 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | 0.16 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | 0.20 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.06 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.13 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.12 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.01 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.12 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.02 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -0.07 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -0.10 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -0.10 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.02 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.01 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.03 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.02 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.06 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.04 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | 0.01 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 0.06 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 0.05 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.07 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.04 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.04 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.05 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.01 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.02 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 0.00 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | -0.02 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 0.04 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.16* |
| schedule_tuned | - | +0.12* |
| schedule_replay | ppo_res_e10 | -0.08* / -0.06* / -0.09* |
| schedule_replay | ppo_res_lstm | -0.05* / +0.00 / -0.02 |
| schedule_replay | ppo_ressched_e10 | -0.05* / -0.00 / -0.01 |
| discovery | ppo_res_e10 | -0.20* / -0.17* / -0.21* |
| discovery | ppo_res_lstm | -0.16* / -0.11* / -0.14* |
| discovery | ppo_ressched_e10 | -0.17* / -0.12* / -0.12* |
| feedback_det | ppo_res_e10 | +0.36* / +0.39* / +0.39* |
| feedback_det | ppo_res_lstm | +0.33* / +0.33* / +0.22* |
| feedback_det | ppo_ressched_e10 | +0.38* / +0.31* / +0.20* |
| feedback_sampled | ppo_res_e10 | +0.35* / +0.39* / +0.32* |
| feedback_sampled | ppo_res_lstm | +0.30* / +0.30* / +0.23* |
| feedback_sampled | ppo_ressched_e10 | +0.35* / +0.32* / +0.20* |
| noise | ppo_res_e10 | -0.05* / -0.05* / -0.01 |
| noise | ppo_res_lstm | -0.07* / -0.07* / -0.02 |
| noise | ppo_ressched_e10 | -0.01 / -0.08* / -0.01 |
| policy_mean | ppo_res_e10 | -0.12* / -0.19* / -0.18* |
| policy_mean | ppo_res_lstm | -0.07* / -0.18* / -0.08* |
| policy_mean | ppo_ressched_e10 | -0.13* / -0.16* / -0.17* |
| beyond_mean | ppo_res_e10 | +0.40* / +0.53* / +0.49* |
| beyond_mean | ppo_res_lstm | +0.35* / +0.51* / +0.28* |
| beyond_mean | ppo_ressched_e10 | +0.46* / +0.47* / +0.35* |
| vs_bar_det | ppo_res_e10 | +0.16* / +0.22* / +0.19* |
| vs_bar_det | ppo_res_lstm | +0.17* / +0.22* / +0.08* |
| vs_bar_det | ppo_ressched_e10 | +0.21* / +0.19* / +0.07* |
| vs_bar_sampled | ppo_res_e10 | +0.10* / +0.17* / +0.10* |
| vs_bar_sampled | ppo_res_lstm | +0.07* / +0.11* / +0.07* |
| vs_bar_sampled | ppo_ressched_e10 | +0.17* / +0.12* / +0.07* |
| vs_best10_det | ppo_res_e10 | +0.16* / +0.22* / +0.19* |
| vs_best10_det | ppo_res_lstm | +0.17* / +0.22* / +0.08* |
| vs_best10_det | ppo_ressched_e10 | +0.21* / +0.19* / +0.07* |
| total_det | ppo_res_e10 | +0.44* / +0.50* / +0.47* |
| total_det | ppo_res_lstm | +0.44* / +0.49* / +0.36* |
| total_det | ppo_ressched_e10 | +0.49* / +0.47* / +0.35* |
| partial_in_det | ppo_res_e10 | +0.38* / +0.42* / +0.35* |
| partial_in_det | ppo_res_lstm | +0.32* / +0.34* / +0.21* |
| partial_in_det | ppo_ressched_e10 | +0.28* / +0.33* / +0.22* |
| partial_rs_det | ppo_res_e10 | +0.03 / +0.04 / +0.07 |
| partial_rs_det | ppo_res_lstm | +0.10* / +0.08 / +0.15* |
| partial_rs_det | ppo_ressched_e10 | +0.01 / -0.00 / +0.03 |
| partial_in_sampled | ppo_res_e10 | +0.35* / +0.42* / +0.35* |
| partial_in_sampled | ppo_res_lstm | +0.29* / +0.31* / +0.26* |
| partial_in_sampled | ppo_ressched_e10 | +0.36* / +0.33* / +0.28* |
| partial_rs_sampled | ppo_res_e10 | -0.02 / +0.10* / +0.06 |
| partial_rs_sampled | ppo_res_lstm | +0.10* / -0.03 / +0.08* |
| partial_rs_sampled | ppo_ressched_e10 | +0.01 / +0.01 / -0.01 |
| vs_schedule_det | ppo_res_e10 | +0.16* / +0.22* / +0.19* |
| vs_schedule_det | ppo_res_lstm | +0.17* / +0.22* / +0.08* |
| vs_schedule_det | ppo_ressched_e10 | +0.21* / +0.19* / +0.07* |
| vs_schedule_sampled | ppo_res_e10 | +0.10* / +0.17* / +0.10* |
| vs_schedule_sampled | ppo_res_lstm | +0.07* / +0.11* / +0.07* |
| vs_schedule_sampled | ppo_ressched_e10 | +0.17* / +0.12* / +0.07* |
| event_clock | ppo_res_e10 | +0.02 / +0.03 / +0.04 |
| event_clock | ppo_res_lstm | +0.14* / +0.00 / +0.02 |
| event_clock | ppo_ressched_e10 | +0.09* / +0.10* / +0.15* |
| feedback_event_det | ppo_res_e10 | +0.34* / +0.36* / +0.35* |
| feedback_event_det | ppo_res_lstm | +0.19* / +0.33* / +0.20* |
| feedback_event_det | ppo_ressched_e10 | +0.30* / +0.21* / +0.05 |
| partial_in_event_det | ppo_res_e10 | +0.34* / +0.36* / +0.36* |
| partial_in_event_det | ppo_res_lstm | +0.20* / +0.34* / +0.21* |
| partial_in_event_det | ppo_ressched_e10 | +0.29* / +0.34* / +0.22* |
| partial_rs_event_det | ppo_res_e10 | +0.04 / -0.03 / +0.09* |
| partial_rs_event_det | ppo_res_lstm | +0.24* / +0.08 / +0.31* |
| partial_rs_event_det | ppo_ressched_e10 | +0.34* / +0.39* / +0.36* |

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
| R4det | ppo_ressched_e10_s3_tf | 0.89 | 7.13 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.82 | 6.56 |
| R4det | ppo_ressched_e10_s4_tf | 0.89 | 7.12 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.86 | 6.89 |
| R4det | ppo_ressched_e10_s5_tf | 0.88 | 7.05 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.91 | 7.29 |
| PRin | prin_ppo_res_e10_s3_tf | 0.81 | 6.48 |
| PRin | prin_ppo_res_e10_s4_tf | 0.83 | 6.65 |
| PRin | prin_ppo_res_e10_s5_tf | 0.80 | 6.41 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.82 | 6.64 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.85 | 6.80 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.86 | 6.89 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.89 | 7.13 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.84 | 6.76 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.78 | 6.25 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.86 | 6.89 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.85 | 6.80 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.82 | 6.57 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.89 | 7.14 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.82 | 6.57 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.90 | 7.19 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.83 | 6.65 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.82 | 6.62 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.81 | 6.49 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.80 | 6.41 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.85 | 6.81 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.87 | 6.96 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.80 | 6.39 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.83 | 6.65 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.80 | 6.40 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.89 | 7.12 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.89 | 7.13 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.81 | 6.56 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.83 | 6.65 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.89 | 7.13 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.90 | 7.20 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.85 | 6.81 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.83 | 6.69 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.84 | 6.72 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.80 | 6.47 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.86 | 6.89 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.82 | 6.57 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.84 | 6.80 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.87 | 6.95 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.80 | 6.42 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.80 | 6.42 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.80 | 6.40 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.83 | 6.70 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.83 | 6.66 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.86 | 6.89 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.87 | 7.03 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.83 | 6.73 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.79 | 6.37 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.82 | 6.64 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.84 | 6.73 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.80 | 6.41 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.84 | 6.73 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.80 | 6.48 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.82 | 6.57 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.82 | 6.56 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.82 | 6.57 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.83 | 6.64 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.85 | 6.81 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.83 | 6.65 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.80 | 6.40 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.82 | 6.57 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.82 | 6.57 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.86 | 6.88 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.86 | 6.87 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.81 | 6.49 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.86 | 6.92 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.79 | 6.31 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.81 | 6.49 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.87 | 6.95 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.83 | 6.65 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.83 | 6.64 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.79 | 6.33 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.78 | 6.24 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.87 | 6.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.86 | 6.88 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.87 | 7.00 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.84 | 6.72 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.86 | 6.94 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.85 | 6.79 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.84 | 6.72 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.79 | 6.33 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.84 | 6.72 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.77 | 6.17 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.75 | 5.99 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.77 | 6.16 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.78 | 6.24 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.80 | 6.40 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.83 | 6.64 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.79 | 6.32 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.87 | 7.04 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.81 | 6.48 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.29* |
| schedule_tuned | - | +0.17 |
| schedule_replay | ppo_res_e10 | +0.47 / +0.39 / +0.50 |
| schedule_replay | ppo_res_lstm | +0.22 / +0.44 / +0.30 |
| schedule_replay | ppo_ressched_e10 | +0.23 / -0.17 / +0.23 |
| discovery | ppo_res_e10 | +0.30 / +0.22 / +0.33 |
| discovery | ppo_res_lstm | +0.05 / +0.27 / +0.13 |
| discovery | ppo_ressched_e10 | +0.06 / -0.34 / +0.06 |
| feedback_det | ppo_res_e10 | +0.16 / -0.17 / -0.20 |
| feedback_det | ppo_res_lstm | -0.22 / +0.03 / -0.07 |
| feedback_det | ppo_ressched_e10 | +0.40 / +0.80* / +0.32 |
| feedback_sampled | ppo_res_e10 | +0.88* / +0.66 / -0.08 |
| feedback_sampled | ppo_res_lstm | +0.64 / -0.23 / +0.08 |
| feedback_sampled | ppo_ressched_e10 | +0.24 / -0.15 / +0.81* |
| noise | ppo_res_e10 | -0.79* / -0.89* / -0.84* |
| noise | ppo_res_lstm | -0.48 / -0.54 / -0.15 |
| noise | ppo_ressched_e10 | -0.40 / +0.72 / -0.24 |
| policy_mean | ppo_res_e10 | -0.01 / +0.42 / -0.18 |
| policy_mean | ppo_res_lstm | -0.01 / +0.46 / +0.15 |
| policy_mean | ppo_ressched_e10 | +0.14 / -0.17 / -0.25 |
| beyond_mean | ppo_res_e10 | +0.64* / -0.20 / +0.49 |
| beyond_mean | ppo_res_lstm | +0.00 / +0.02 / +0.08 |
| beyond_mean | ppo_ressched_e10 | +0.49 / +0.80* / +0.80* |
| vs_bar_det | ppo_res_e10 | +0.47 / +0.05 / +0.13 |
| vs_bar_det | ppo_res_lstm | -0.17 / +0.31 / +0.06 |
| vs_bar_det | ppo_ressched_e10 | +0.46 / +0.46 / +0.38 |
| vs_bar_sampled | ppo_res_e10 | +0.39 / -0.02 / -0.58 |
| vs_bar_sampled | ppo_res_lstm | +0.22 / -0.49 / +0.06 |
| vs_bar_sampled | ppo_ressched_e10 | -0.10 / +0.23 / +0.63* |
| vs_best10_det | ppo_res_e10 | +0.94* / +0.53 / +0.61 |
| vs_best10_det | ppo_res_lstm | +0.30 / +0.78* / +0.54 |
| vs_best10_det | ppo_ressched_e10 | +0.94* / +0.93* / +0.86* |
| total_det | ppo_res_e10 | +1.92* / +1.51* / +1.59* |
| total_det | ppo_res_lstm | +1.28* / +1.76* / +1.52* |
| total_det | ppo_ressched_e10 | +1.92* / +1.92* / +1.84* |
| partial_in_det | ppo_res_e10 | +0.65* / +0.07 / +0.39 |
| partial_in_det | ppo_res_lstm | -0.15 / +0.17 / -0.16 |
| partial_in_det | ppo_ressched_e10 | -0.00 / +0.36 / +0.80* |
| partial_rs_det | ppo_res_e10 | +0.48 / -0.42 / -0.40 |
| partial_rs_det | ppo_res_lstm | -0.31 / +0.28 / +0.00 |
| partial_rs_det | ppo_ressched_e10 | +0.66* / +0.23 / +0.48 |
| partial_in_sampled | ppo_res_e10 | +0.64* / -0.16 / -0.88* |
| partial_in_sampled | ppo_res_lstm | +0.49 / -0.48 / +0.32 |
| partial_in_sampled | ppo_ressched_e10 | -0.56 / -0.23 / +0.73* |
| partial_rs_sampled | ppo_res_e10 | +0.32 / +0.28 / -0.56 |
| partial_rs_sampled | ppo_res_lstm | +0.15 / -0.24 / -0.00 |
| partial_rs_sampled | ppo_ressched_e10 | +0.08 / +0.32 / +0.73* |
| vs_schedule_det | ppo_res_e10 | +0.47 / +0.05 / +0.13 |
| vs_schedule_det | ppo_res_lstm | -0.17 / +0.31 / +0.06 |
| vs_schedule_det | ppo_ressched_e10 | +0.46 / +0.46 / +0.38 |
| vs_schedule_sampled | ppo_res_e10 | +0.39 / -0.02 / -0.58 |
| vs_schedule_sampled | ppo_res_lstm | +0.22 / -0.49 / +0.06 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.10 / +0.23 / +0.63* |
| event_clock | ppo_res_e10 | -0.39 / -0.24 / -0.19 |
| event_clock | ppo_res_lstm | -0.07 / -0.54 / -0.23 |
| event_clock | ppo_ressched_e10 | -0.15 / +0.56* / +0.15 |
| feedback_event_det | ppo_res_e10 | +0.56 / +0.08 / -0.01 |
| feedback_event_det | ppo_res_lstm | -0.15 / +0.57* / +0.16 |
| feedback_event_det | ppo_ressched_e10 | +0.56 / +0.24 / +0.17 |
| partial_in_event_det | ppo_res_e10 | +0.24 / -0.08 / +0.23 |
| partial_in_event_det | ppo_res_lstm | -0.64* / +0.40 / -0.47 |
| partial_in_event_det | ppo_ressched_e10 | +0.47 / +0.50 / +0.55* |
| partial_rs_event_det | ppo_res_e10 | +0.33 / -0.23 / +0.38 |
| partial_rs_event_det | ppo_res_lstm | +0.07 / +0.57 / +0.02 |
| partial_rs_event_det | ppo_ressched_e10 | +0.47 / +0.23 / +0.01 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.23 | 2.26 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.28 | 2.53 |
| R4det | ppo_ressched_e10_s4_tf | 0.20 | 2.63 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.16 | 2.67 |
| R4det | ppo_ressched_e10_s5_tf | 0.22 | 2.89 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.18 | 2.45 |
| PRin | prin_ppo_res_e10_s3_tf | 0.22 | 2.35 |
| PRin | prin_ppo_res_e10_s4_tf | 0.34 | 2.97 |
| PRin | prin_ppo_res_e10_s5_tf | 0.31 | 2.47 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.18 | 2.41 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.22 | 1.96 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.32 | 2.60 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.23 | 2.76 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.19 | 2.87 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.28 | 2.83 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.15 | 2.23 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.24 | 1.91 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.28 | 2.25 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.24 | 3.14 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.22 | 1.84 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.26 | 2.03 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.25 | 3.06 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.15 | 2.62 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.26 | 3.07 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.18 | 1.92 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.31 | 2.65 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.22 | 1.74 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.26 | 2.87 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.16 | 1.39 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.23 | 1.78 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.22 | 2.58 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.20 | 3.20 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.31 | 3.29 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.28 | 2.23 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.24 | 2.51 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.38 | 3.03 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.17 | 2.18 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.24 | 2.35 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.24 | 2.00 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.24 | 2.74 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.17 | 2.92 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.20 | 2.41 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.37 | 3.03 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.24 | 2.35 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.22 | 1.74 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.16 | 2.22 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.32 | 2.92 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.33 | 2.61 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.25 | 2.64 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.17 | 2.71 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.17 | 2.25 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.33 | 2.62 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.18 | 1.82 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.24 | 1.85 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.23 | 2.66 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.22 | 2.11 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.23 | 1.95 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.27 | 2.71 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.19 | 3.24 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.23 | 2.83 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.18 | 2.43 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.33 | 2.76 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.32 | 2.63 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.17 | 2.70 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.27 | 2.43 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.26 | 2.18 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.20 | 1.98 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.19 | 3.24 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.21 | 1.86 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.19 | 1.89 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.27 | 2.14 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.30 | 2.35 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.18 | 2.72 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.21 | 1.63 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.29 | 2.28 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.31 | 2.77 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.15 | 2.23 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.30 | 2.46 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.17 | 2.34 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.31 | 2.55 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.30 | 2.38 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.16 | 2.54 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.18 | 1.56 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.21 | 1.82 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.18 | 2.39 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.09 | 2.65 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.30 | 2.92 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.27 | 2.59 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.32 | 2.98 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.23 | 1.90 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.22 | 2.64 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.17 | 1.55 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.18 | 1.68 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.19 | 2.24 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.20 | 2.60 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.21 | 2.21 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.76* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | -0.27 / -0.06 / -0.23 |
| schedule_replay | ppo_res_lstm | -0.07 / -1.05* / -0.79* |
| schedule_replay | ppo_ressched_e10 | -0.22 / +0.03 / +0.31 |
| discovery | ppo_res_e10 | -0.27 / -0.06 / -0.23 |
| discovery | ppo_res_lstm | -0.07 / -1.05* / -0.79 |
| discovery | ppo_ressched_e10 | -0.22 / +0.03 / +0.31 |
| feedback_det | ppo_res_e10 | +0.12 / -0.34 / -0.33 |
| feedback_det | ppo_res_lstm | +0.66 / +0.62 / +1.10* |
| feedback_det | ppo_ressched_e10 | -0.13 / -0.01 / -0.04 |
| feedback_sampled | ppo_res_e10 | +0.20 / -1.24* / +0.42 |
| feedback_sampled | ppo_res_lstm | +0.34 / +0.80 / +0.08 |
| feedback_sampled | ppo_ressched_e10 | +0.28 / +0.07 / +0.25 |
| noise | ppo_res_e10 | +0.25 / +0.43 / -0.48 |
| noise | ppo_res_lstm | +0.10 / -0.01 / -0.14 |
| noise | ppo_ressched_e10 | -0.15 / -0.05 / -0.72 |
| policy_mean | ppo_res_e10 | -0.72 / -0.47 / -0.26 |
| policy_mean | ppo_res_lstm | +0.11 / -0.98* / -0.33 |
| policy_mean | ppo_ressched_e10 | +0.16 / -0.38 / -0.15 |
| beyond_mean | ppo_res_e10 | +0.56 / +0.06 / -0.30 |
| beyond_mean | ppo_res_lstm | +0.48 / +0.55 / +0.64 |
| beyond_mean | ppo_ressched_e10 | -0.51 / +0.41 / +0.42 |
| vs_bar_det | ppo_res_e10 | -0.15 / -0.41 / -0.56 |
| vs_bar_det | ppo_res_lstm | +0.59 / -0.43 / +0.31 |
| vs_bar_det | ppo_ressched_e10 | -0.35 / +0.02 / +0.27 |
| vs_bar_sampled | ppo_res_e10 | +0.18 / -0.88 / -0.30 |
| vs_bar_sampled | ppo_res_lstm | +0.37 / -0.26 / -0.85* |
| vs_bar_sampled | ppo_ressched_e10 | -0.09 / +0.06 / -0.16 |
| vs_best10_det | ppo_res_e10 | +0.58 / +0.32 / +0.17 |
| vs_best10_det | ppo_res_lstm | +1.32* / +0.30 / +1.04 |
| vs_best10_det | ppo_ressched_e10 | +0.38 / +0.75 / +1.00 |
| total_det | ppo_res_e10 | +1.61* / +1.35* / +1.20* |
| total_det | ppo_res_lstm | +2.35* / +1.33* / +2.07* |
| total_det | ppo_ressched_e10 | +1.41* / +1.78* / +2.04* |
| partial_in_det | ppo_res_e10 | +0.11 / -0.77 / -0.42 |
| partial_in_det | ppo_res_lstm | +0.79 / +0.22 / +0.32 |
| partial_in_det | ppo_ressched_e10 | -0.50 / -0.24 / +0.05 |
| partial_rs_det | ppo_res_e10 | +0.22 / -0.30 / -0.98 |
| partial_rs_det | ppo_res_lstm | +1.02 / -0.17 / +0.91 |
| partial_rs_det | ppo_ressched_e10 | -0.48 / -0.29 / +0.48 |
| partial_in_sampled | ppo_res_e10 | +0.87 / -0.92 / +0.57 |
| partial_in_sampled | ppo_res_lstm | +0.11 / +0.96* / -0.02 |
| partial_in_sampled | ppo_ressched_e10 | -0.06 / -0.53 / -0.84* |
| partial_rs_sampled | ppo_res_e10 | +0.17 / -0.09 / +0.46 |
| partial_rs_sampled | ppo_res_lstm | +0.32 / +0.24 / -0.19 |
| partial_rs_sampled | ppo_ressched_e10 | -0.18 / -0.58 / -0.38 |
| vs_schedule_det | ppo_res_e10 | -0.15 / -0.41 / -0.56 |
| vs_schedule_det | ppo_res_lstm | +0.59 / -0.43 / +0.31 |
| vs_schedule_det | ppo_ressched_e10 | -0.35 / +0.02 / +0.27 |
| vs_schedule_sampled | ppo_res_e10 | +0.18 / -0.88* / -0.30 |
| vs_schedule_sampled | ppo_res_lstm | +0.37 / -0.26 / -0.85* |
| vs_schedule_sampled | ppo_ressched_e10 | -0.09 / +0.06 / -0.16 |
| event_clock | ppo_res_e10 | +0.09 / +0.21 / +0.25 |
| event_clock | ppo_res_lstm | +0.16 / +0.87* / +0.36 |
| event_clock | ppo_ressched_e10 | -0.41 / +0.59 / -1.06* |
| feedback_event_det | ppo_res_e10 | +0.02 / -0.56 / -0.58 |
| feedback_event_det | ppo_res_lstm | +0.50 / -0.26 / +0.74 |
| feedback_event_det | ppo_ressched_e10 | +0.28 / -0.60 / +1.02* |
| partial_in_event_det | ppo_res_e10 | +0.23 / +0.30 / -0.20 |
| partial_in_event_det | ppo_res_lstm | +0.06 / +0.34 / +0.88 |
| partial_in_event_det | ppo_ressched_e10 | -0.80 / +0.01 / -0.19 |
| partial_rs_event_det | ppo_res_e10 | -0.57 / -0.14 / +0.31 |
| partial_rs_event_det | ppo_res_lstm | +0.98* / -0.74 / +0.31 |
| partial_rs_event_det | ppo_ressched_e10 | -0.38 / -0.07 / +0.64 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.37 | 5.14 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.31 | 4.92 |
| R4det | ppo_ressched_e10_s4_tf | 0.31 | 4.74 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.26 | 4.83 |
| R4det | ppo_ressched_e10_s5_tf | 0.38 | 5.35 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.44 | 5.53 |
| PRin | prin_ppo_res_e10_s3_tf | 0.15 | 3.17 |
| PRin | prin_ppo_res_e10_s4_tf | 0.08 | 2.70 |
| PRin | prin_ppo_res_e10_s5_tf | 0.16 | 3.05 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.06 | 2.59 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.05 | 2.25 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.11 | 3.28 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.27 | 4.12 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.21 | 3.85 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.23 | 4.39 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.20 | 3.81 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.16 | 3.27 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.19 | 3.40 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.08 | 2.61 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.06 | 2.26 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.11 | 2.81 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.20 | 4.11 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.21 | 4.06 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.21 | 3.73 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.15 | 3.19 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.12 | 2.80 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.19 | 3.37 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.11 | 2.81 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.07 | 2.71 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.08 | 2.94 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.28 | 4.46 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.24 | 4.12 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.13 | 3.30 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.03 | 2.38 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.13 | 3.42 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.19 | 4.13 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.05 | 2.69 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.14 | 2.96 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.05 | 2.65 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.33 | 5.09 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.29 | 4.59 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.42 | 5.43 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.06 | 2.61 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.06 | 3.19 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.06 | 2.79 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.06 | 2.71 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.07 | 2.68 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.03 | 2.66 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.16 | 4.56 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.11 | 3.16 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.26 | 4.07 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.18 | 3.48 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.13 | 3.19 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.13 | 3.25 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.09 | 2.79 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.09 | 2.72 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.05 | 2.28 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.32 | 4.78 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.28 | 4.61 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.33 | 5.35 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.09 | 2.75 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.05 | 2.53 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.07 | 2.97 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.07 | 2.55 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.03 | 2.23 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.06 | 2.55 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.20 | 3.47 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.16 | 3.27 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.19 | 3.28 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.04 | 2.36 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.06 | 2.67 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.05 | 2.46 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.02 | 2.23 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.05 | 2.55 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.03 | 2.37 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | 1.99 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | 1.81 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.01 | 1.94 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.03 | 2.34 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.03 | 2.23 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.05 | 2.64 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.08 | 2.65 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.10 | 2.81 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.11 | 2.85 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.22 | 3.84 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.23 | 4.06 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.22 | 4.00 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.09 | 2.61 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.11 | 2.56 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.11 | 2.81 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.09 | 2.74 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.04 | 2.42 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.06 | 2.54 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.22 | 3.92 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.20 | 3.85 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.15 | 3.53 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.17 |
| schedule_tuned | - | +1.26* |
| schedule_replay | ppo_res_e10 | +0.30* / +0.18 / +0.59* |
| schedule_replay | ppo_res_lstm | +0.61* / +0.77* / +0.80* |
| schedule_replay | ppo_ressched_e10 | +1.80* / +2.02* / +1.95* |
| discovery | ppo_res_e10 | -0.97* / -1.08* / -0.67 |
| discovery | ppo_res_lstm | -0.66 / -0.50 / -0.46 |
| discovery | ppo_ressched_e10 | +0.53 / +0.76 / +0.69 |
| feedback_det | ppo_res_e10 | +1.85* / +1.82* / +1.64* |
| feedback_det | ppo_res_lstm | +0.89* / +0.33 / +0.72* |
| feedback_det | ppo_ressched_e10 | +1.30* / +0.68 / +1.35* |
| feedback_sampled | ppo_res_e10 | +0.84* / +0.66* / +1.36* |
| feedback_sampled | ppo_res_lstm | +0.36 / +0.29 / +1.04* |
| feedback_sampled | ppo_ressched_e10 | +1.00* / +0.98* / +2.00* |
| noise | ppo_res_e10 | +0.27 / +0.33 / +0.17 |
| noise | ppo_res_lstm | +0.09 / -0.40 / -0.31 |
| noise | ppo_ressched_e10 | +0.08 / -0.22 / -0.47 |
| policy_mean | ppo_res_e10 | +0.32* / +0.62* / +0.41* |
| policy_mean | ppo_res_lstm | +0.19* / +0.51* / +0.33* |
| policy_mean | ppo_ressched_e10 | -0.06 / -0.23* / -0.10 |
| beyond_mean | ppo_res_e10 | +1.83* / +1.39* / +1.82* |
| beyond_mean | ppo_res_lstm | +1.31* / +0.59* / +1.20* |
| beyond_mean | ppo_ressched_e10 | +3.16* / +2.93* / +3.41* |
| vs_bar_det | ppo_res_e10 | +0.88* / +0.74* / +0.97* |
| vs_bar_det | ppo_res_lstm | +0.23 / -0.17 / +0.26 |
| vs_bar_det | ppo_ressched_e10 | +1.84* / +1.43* / +2.04* |
| vs_bar_sampled | ppo_res_e10 | +0.14 / -0.08 / +0.86* |
| vs_bar_sampled | ppo_res_lstm | -0.20 / -0.60* / +0.27 |
| vs_bar_sampled | ppo_ressched_e10 | +1.61* / +1.52* / +2.22* |
| vs_best10_det | ppo_res_e10 | +0.88* / +0.74* / +0.97* |
| vs_best10_det | ppo_res_lstm | +0.23 / -0.17 / +0.26 |
| vs_best10_det | ppo_ressched_e10 | +1.84* / +1.43* / +2.04* |
| total_det | ppo_res_e10 | +2.31* / +2.18* / +2.40* |
| total_det | ppo_res_lstm | +1.66* / +1.26* / +1.70* |
| total_det | ppo_ressched_e10 | +3.27* / +2.87* / +3.47* |
| partial_in_det | ppo_res_e10 | +1.02* / +1.36* / +1.22* |
| partial_in_det | ppo_res_lstm | +0.95* / +0.88* / +0.30 |
| partial_in_det | ppo_ressched_e10 | +1.02* / +0.89* / +0.96* |
| partial_rs_det | ppo_res_e10 | +1.81* / +0.63* / +0.14 |
| partial_rs_det | ppo_res_lstm | +0.85* / +0.18 / +0.92* |
| partial_rs_det | ppo_ressched_e10 | +0.06 / +0.15 / -0.08 |
| partial_in_sampled | ppo_res_e10 | +0.25 / +0.42 / +0.80* |
| partial_in_sampled | ppo_res_lstm | +0.29 / -0.00 / +0.64* |
| partial_in_sampled | ppo_ressched_e10 | +0.46 / +0.71* / +2.23* |
| partial_rs_sampled | ppo_res_e10 | -0.04 / +0.03 / +0.92* |
| partial_rs_sampled | ppo_res_lstm | +0.32 / -0.01 / +1.30* |
| partial_rs_sampled | ppo_ressched_e10 | +0.14 / +0.22 / +0.18 |
| vs_schedule_det | ppo_res_e10 | +0.88* / +0.74* / +0.97* |
| vs_schedule_det | ppo_res_lstm | +0.23 / -0.17 / +0.26 |
| vs_schedule_det | ppo_ressched_e10 | +1.84* / +1.43* / +2.04* |
| vs_schedule_sampled | ppo_res_e10 | +0.14 / -0.08 / +0.86* |
| vs_schedule_sampled | ppo_res_lstm | -0.20 / -0.60* / +0.27 |
| vs_schedule_sampled | ppo_ressched_e10 | +1.61* / +1.52* / +2.22* |
| event_clock | ppo_res_e10 | +0.41* / +0.30 / +0.33 |
| event_clock | ppo_res_lstm | -0.10 / -0.59* / -0.30 |
| event_clock | ppo_ressched_e10 | -0.38 / -0.80* / -0.71 |
| feedback_event_det | ppo_res_e10 | +1.44* / +1.52* / +1.30* |
| feedback_event_det | ppo_res_lstm | +0.99* / +0.91* / +1.02* |
| feedback_event_det | ppo_ressched_e10 | +1.68* / +1.48* / +2.07* |
| partial_in_event_det | ppo_res_e10 | +0.38 / +0.79* / +0.88* |
| partial_in_event_det | ppo_res_lstm | +0.93* / +0.88* / +0.76* |
| partial_in_event_det | ppo_ressched_e10 | +1.03* / +0.69* / +1.62* |
| partial_rs_event_det | ppo_res_e10 | +1.58* / +0.86* / +1.49* |
| partial_rs_event_det | ppo_res_lstm | +0.83* / +0.46 / +0.91* |
| partial_rs_event_det | ppo_ressched_e10 | +0.59 / +1.58* / +1.28* |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | -0.89 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | -0.86 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | -0.87 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | -0.89 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | -0.97 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | -0.94 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | -0.84 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | -0.88 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | -0.83 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | -0.82 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | -0.85 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | -0.85 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | -0.88 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | -0.87 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | -0.91 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | -0.82 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | -0.86 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | -0.89 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | -0.84 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | -0.86 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | -0.86 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | -0.94 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | -0.92 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | -0.91 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | -0.85 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -0.88 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -0.91 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | -0.83 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | -0.88 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -0.89 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | -0.90 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | -0.91 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | -0.88 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | -0.85 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | -0.85 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | -0.88 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | -0.85 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | -0.84 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | -0.89 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | -0.91 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | -0.85 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | -0.94 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | -0.89 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | -0.86 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | -0.84 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | -0.87 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | -0.89 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | -0.94 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | -0.85 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | -0.90 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | -0.87 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | -0.93 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | -0.84 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | -0.92 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | -0.84 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | -0.88 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | -0.97 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | -0.89 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | -0.87 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | -0.91 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | -0.90 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | -0.87 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | -0.86 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | -0.87 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | -0.88 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | -0.89 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | -0.93 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | -0.94 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | -0.94 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.92 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.91 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.93 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.90 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.90 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.92 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -0.89 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -0.95 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -0.95 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.86 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.86 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.88 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.83 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.88 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.88 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | -0.89 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | -0.87 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | -1.00 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.93 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.85 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.90 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.87 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.92 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.95 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | -0.93 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | -0.97 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | -0.96 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.34* |
| schedule_tuned | - | +0.02 |
| schedule_replay | ppo_res_e10 | +0.04 / +0.05 / +0.02 |
| schedule_replay | ppo_res_lstm | +0.07* / +0.02 / +0.03 |
| schedule_replay | ppo_ressched_e10 | +0.01 / +0.04 / -0.09* |
| discovery | ppo_res_e10 | +0.02 / +0.03 / -0.00 |
| discovery | ppo_res_lstm | +0.05 / +0.00 / +0.00 |
| discovery | ppo_ressched_e10 | -0.01 / +0.02 / -0.12* |
| feedback_det | ppo_res_e10 | +0.02 / +0.01 / +0.04 |
| feedback_det | ppo_res_lstm | -0.03 / +0.04 / +0.03 |
| feedback_det | ppo_ressched_e10 | -0.00 / -0.01 / +0.03 |
| feedback_sampled | ppo_res_e10 | +0.07 / -0.04 / +0.06 |
| feedback_sampled | ppo_res_lstm | +0.05 / +0.01 / +0.04 |
| feedback_sampled | ppo_ressched_e10 | +0.06 / +0.08 / +0.03 |
| noise | ppo_res_e10 | -0.06 / +0.00 / -0.02 |
| noise | ppo_res_lstm | -0.05 / -0.04 / -0.07 |
| noise | ppo_ressched_e10 | -0.04 / -0.11* / +0.03 |
| policy_mean | ppo_res_e10 | -0.02 / -0.01 / -0.03 |
| policy_mean | ppo_res_lstm | +0.00 / +0.00 / -0.02 |
| policy_mean | ppo_ressched_e10 | +0.01 / -0.04 / -0.05 |
| beyond_mean | ppo_res_e10 | +0.07 / +0.07 / +0.09 |
| beyond_mean | ppo_res_lstm | +0.04 / +0.06 / +0.08* |
| beyond_mean | ppo_ressched_e10 | -0.00 / +0.07* / -0.02 |
| vs_bar_det | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| vs_bar_det | ppo_res_lstm | +0.02 / +0.05 / +0.03 |
| vs_bar_det | ppo_ressched_e10 | -0.01 / +0.01 / -0.08 |
| vs_bar_sampled | ppo_res_e10 | +0.03 / -0.02 / +0.04 |
| vs_bar_sampled | ppo_res_lstm | +0.06 / -0.03 / -0.03 |
| vs_bar_sampled | ppo_ressched_e10 | +0.02 / -0.01 / -0.06 |
| vs_best10_det | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| vs_best10_det | ppo_res_lstm | +0.02 / +0.05 / +0.03 |
| vs_best10_det | ppo_ressched_e10 | -0.01 / +0.01 / -0.08 |
| total_det | ppo_res_e10 | +0.40* / +0.40* / +0.41* |
| total_det | ppo_res_lstm | +0.39* / +0.41* / +0.40* |
| total_det | ppo_ressched_e10 | +0.35* / +0.38* / +0.28* |
| partial_in_det | ppo_res_e10 | -0.01 / +0.04 / -0.01 |
| partial_in_det | ppo_res_lstm | -0.04 / +0.01 / +0.00 |
| partial_in_det | ppo_ressched_e10 | -0.02 / -0.00 / -0.05 |
| partial_rs_det | ppo_res_e10 | +0.00 / -0.00 / +0.04 |
| partial_rs_det | ppo_res_lstm | -0.01 / +0.00 / +0.04 |
| partial_rs_det | ppo_ressched_e10 | +0.02 / -0.02 / -0.02 |
| partial_in_sampled | ppo_res_e10 | -0.00 / -0.02 / +0.06 |
| partial_in_sampled | ppo_res_lstm | +0.01 / -0.02 / -0.03 |
| partial_in_sampled | ppo_ressched_e10 | +0.03 / +0.02 / -0.06 |
| partial_rs_sampled | ppo_res_e10 | +0.08 / -0.06 / +0.07 |
| partial_rs_sampled | ppo_res_lstm | +0.02 / -0.03 / +0.06 |
| partial_rs_sampled | ppo_ressched_e10 | +0.02 / -0.02 / -0.03 |
| vs_schedule_det | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| vs_schedule_det | ppo_res_lstm | +0.02 / +0.05 / +0.03 |
| vs_schedule_det | ppo_ressched_e10 | -0.01 / +0.01 / -0.08 |
| vs_schedule_sampled | ppo_res_e10 | +0.03 / -0.02 / +0.04 |
| vs_schedule_sampled | ppo_res_lstm | +0.06 / -0.03 / -0.03 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.02 / -0.01 / -0.06 |
| event_clock | ppo_res_e10 | -0.04 / -0.02 / +0.03 |
| event_clock | ppo_res_lstm | -0.04 / -0.00 / -0.01 |
| event_clock | ppo_ressched_e10 | -0.04 / -0.08* / +0.05 |
| feedback_event_det | ppo_res_e10 | +0.05 / +0.03 / +0.02 |
| feedback_event_det | ppo_res_lstm | +0.01 / +0.05 / +0.04 |
| feedback_event_det | ppo_ressched_e10 | +0.04 / +0.07 / -0.02 |
| partial_in_event_det | ppo_res_e10 | -0.03 / +0.01 / +0.05 |
| partial_in_event_det | ppo_res_lstm | -0.02 / +0.02 / +0.02 |
| partial_in_event_det | ppo_ressched_e10 | +0.05 / +0.05 / -0.06 |
| partial_rs_event_det | ppo_res_e10 | +0.04 / +0.01 / -0.01 |
| partial_rs_event_det | ppo_res_lstm | +0.01 / +0.05 / +0.09* |
| partial_rs_event_det | ppo_ressched_e10 | -0.04 / +0.03 / -0.09* |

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
| R4det | ppo_ressched_e10_s3_tf | 0.50 | 4.89 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.47 | 4.18 |
| R4det | ppo_ressched_e10_s4_tf | 0.37 | 5.16 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.63 | 5.56 |
| R4det | ppo_ressched_e10_s5_tf | 0.52 | 4.74 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.50 | 4.39 |
| PRin | prin_ppo_res_e10_s3_tf | 0.07 | 0.59 |
| PRin | prin_ppo_res_e10_s4_tf | 0.02 | 1.05 |
| PRin | prin_ppo_res_e10_s5_tf | 0.10 | 0.64 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.37 | 3.09 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.53 | 4.47 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.40 | 3.97 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.52 | 4.75 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.35 | 5.03 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.65 | 5.18 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.15 | 1.28 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.07 | 1.25 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.12 | 1.15 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.33 | 2.88 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.48 | 4.27 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.35 | 4.26 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.35 | 4.41 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.43 | 5.07 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.62 | 4.89 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.07 | 0.55 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.05 | 1.17 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.12 | 1.22 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.28 | 2.44 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.27 | 2.44 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.35 | 3.23 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.35 | 3.71 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.45 | 3.91 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.43 | 3.54 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.08 | 1.07 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.12 | 0.74 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.08 | 0.71 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.37 | 2.85 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.32 | 2.93 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.37 | 3.63 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.45 | 4.62 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.28 | 3.84 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.52 | 4.38 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.08 | 1.21 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.18 | 1.62 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.23 | 2.33 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.32 | 2.47 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.13 | 1.22 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.17 | 2.29 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.03 | 2.99 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.22 | 3.97 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.42 | 4.23 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.15 | 1.06 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.15 | 1.09 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.15 | 1.14 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.25 | 1.92 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.23 | 2.23 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.28 | 2.94 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.37 | 3.84 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.43 | 3.65 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.50 | 4.37 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.20 | 2.10 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.05 | 0.91 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.12 | 1.38 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.25 | 2.00 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.18 | 1.75 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.43 | 4.24 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.33 | 4.66 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.33 | 5.17 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.45 | 3.75 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.10 | 0.58 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.10 | 0.53 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.15 | 0.98 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.15 | 1.25 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.15 | 1.00 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.03 | -0.03 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.08 | 0.42 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -0.29 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.05 | 0.08 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.12 | 0.87 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.12 | 0.72 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.10 | 1.16 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.25 | 1.89 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.38 | 3.31 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.38 | 4.02 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.53 | 4.60 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.25 | 4.68 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.53 | 4.33 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.13 | 1.14 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.13 | 0.86 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.23 | 1.81 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.30 | 2.42 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.32 | 2.82 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.28 | 2.60 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.50 | 4.35 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.35 | 3.52 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.35 | 2.98 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.70 |
| schedule_tuned | - | +4.47* |
| schedule_replay | ppo_res_e10 | +0.10 / -0.05 / +0.39 |
| schedule_replay | ppo_res_lstm | +1.12 / +2.54* / +3.25* |
| schedule_replay | ppo_ressched_e10 | +3.83* / +3.91* / +3.55* |
| discovery | ppo_res_e10 | -4.37* / -4.52* / -4.08* |
| discovery | ppo_res_lstm | -3.35* / -1.93* / -1.21 |
| discovery | ppo_ressched_e10 | -0.64 / -0.55 / -0.91 |
| feedback_det | ppo_res_e10 | +0.81 / +0.37 / -0.04 |
| feedback_det | ppo_res_lstm | +1.11 / +0.38 / -0.97 |
| feedback_det | ppo_ressched_e10 | +0.30 / +0.48 / +0.41 |
| feedback_sampled | ppo_res_e10 | +0.31 / +0.85 / +0.20 |
| feedback_sampled | ppo_res_lstm | +0.32 / +0.36 / +0.58 |
| feedback_sampled | ppo_ressched_e10 | -0.17 / +2.05* / +1.40 |
| noise | ppo_res_e10 | +0.27 / +0.14 / +0.65 |
| noise | ppo_res_lstm | +0.53 / -0.49 / -1.43* |
| noise | ppo_ressched_e10 | -0.24 / -1.17 / -1.34 |
| policy_mean | ppo_res_e10 | -0.19 / -0.24 / +0.21 |
| policy_mean | ppo_res_lstm | +0.48 / +0.23 / -0.80* |
| policy_mean | ppo_ressched_e10 | -0.35 / -1.06* / -0.69* |
| beyond_mean | ppo_res_e10 | +1.10* / +0.55 / +0.15 |
| beyond_mean | ppo_res_lstm | +1.75* / +2.69* / +3.09* |
| beyond_mean | ppo_ressched_e10 | +4.47* / +5.45* / +4.66* |
| vs_bar_det | ppo_res_e10 | -3.56* / -4.15* / -4.12* |
| vs_bar_det | ppo_res_lstm | -2.24* / -1.55* / -2.18* |
| vs_bar_det | ppo_ressched_e10 | -0.35 / -0.08 / -0.50 |
| vs_bar_sampled | ppo_res_e10 | -3.80* / -3.52* / -3.23* |
| vs_bar_sampled | ppo_res_lstm | -2.50* / -2.06* / -2.06* |
| vs_bar_sampled | ppo_ressched_e10 | -1.05 / +0.32 / -0.85 |
| vs_best10_det | ppo_res_e10 | -3.56* / -4.15* / -4.12* |
| vs_best10_det | ppo_res_lstm | -2.24* / -1.55* / -2.18* |
| vs_best10_det | ppo_ressched_e10 | -0.35 / -0.08 / -0.50 |
| total_det | ppo_res_e10 | +1.60* / +1.02* / +1.05* |
| total_det | ppo_res_lstm | +2.93* / +3.62* / +2.99* |
| total_det | ppo_ressched_e10 | +4.82* / +5.09* / +4.67* |
| partial_in_det | ppo_res_e10 | +1.09* / +0.03 / +0.48 |
| partial_in_det | ppo_res_lstm | -0.09 / -0.79 / -0.91 |
| partial_in_det | ppo_ressched_e10 | +0.14 / +0.14 / -0.44 |
| partial_rs_det | ppo_res_e10 | +0.61 / +0.35 / +0.41 |
| partial_rs_det | ppo_res_lstm | +0.15 / +0.76 / -0.58 |
| partial_rs_det | ppo_ressched_e10 | +0.27 / +1.32* / +0.36 |
| partial_in_sampled | ppo_res_e10 | +0.89 / +0.54 / +0.79 |
| partial_in_sampled | ppo_res_lstm | +0.29 / +0.74 / -0.05 |
| partial_in_sampled | ppo_ressched_e10 | +0.48 / +1.65* / +0.84 |
| partial_rs_sampled | ppo_res_e10 | +0.38 / +0.63 / +0.86 |
| partial_rs_sampled | ppo_res_lstm | +0.81 / +0.95 / +0.24 |
| partial_rs_sampled | ppo_ressched_e10 | +0.34 / +1.91* / +0.01 |
| vs_schedule_det | ppo_res_e10 | -3.56* / -4.15* / -4.12* |
| vs_schedule_det | ppo_res_lstm | -2.24* / -1.55* / -2.18* |
| vs_schedule_det | ppo_ressched_e10 | -0.35 / -0.08 / -0.50 |
| vs_schedule_sampled | ppo_res_e10 | -3.80* / -3.52* / -3.23* |
| vs_schedule_sampled | ppo_res_lstm | -2.50* / -2.06* / -2.06* |
| vs_schedule_sampled | ppo_ressched_e10 | -1.05 / +0.32 / -0.85 |
| event_clock | ppo_res_e10 | +1.23* / +0.19 / +0.22 |
| event_clock | ppo_res_lstm | +0.10 / -1.56* / +0.22 |
| event_clock | ppo_ressched_e10 | +0.07 / +0.49 / -0.58 |
| feedback_event_det | ppo_res_e10 | -0.42 / +0.17 / -0.25 |
| feedback_event_det | ppo_res_lstm | +1.01 / +1.94* / -1.18 |
| feedback_event_det | ppo_ressched_e10 | +0.23 / -0.01 / +0.99 |
| partial_in_event_det | ppo_res_e10 | +0.40 / -0.16 / -0.03 |
| partial_in_event_det | ppo_res_lstm | +0.13 / -0.59 / -1.21* |
| partial_in_event_det | ppo_ressched_e10 | +0.48 / +0.10 / -0.15 |
| partial_rs_event_det | ppo_res_e10 | +0.46 / -0.53 / -1.21* |
| partial_rs_event_det | ppo_res_lstm | +0.53 / +2.47* / +0.76 |
| partial_rs_event_det | ppo_ressched_e10 | +1.90* / +1.20* / +0.51 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.52 | 5.26 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.59 | 5.26 |
| R4det | ppo_ressched_e10_s4_tf | 0.51 | 5.71 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.49 | 4.82 |
| R4det | ppo_ressched_e10_s5_tf | 0.73 | 6.20 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.51 | 4.70 |
| PRin | prin_ppo_res_e10_s3_tf | 0.19 | 1.85 |
| PRin | prin_ppo_res_e10_s4_tf | 0.10 | 1.30 |
| PRin | prin_ppo_res_e10_s5_tf | 0.15 | 1.28 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.43 | 3.53 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.38 | 3.42 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.54 | 4.88 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.63 | 5.55 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.46 | 5.76 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.70 | 5.58 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.24 | 2.25 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.13 | 1.56 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.19 | 1.87 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.37 | 3.19 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.35 | 3.02 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.37 | 4.04 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.51 | 5.14 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.54 | 5.93 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.60 | 4.76 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.20 | 1.66 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.16 | 1.86 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.08 | 0.92 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.42 | 3.40 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.30 | 2.43 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.35 | 3.00 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.59 | 5.59 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.58 | 4.76 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.50 | 4.43 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.13 | 1.42 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.13 | 0.84 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.17 | 1.69 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.37 | 2.86 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.36 | 3.20 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.38 | 3.94 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.56 | 5.71 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.55 | 5.39 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.64 | 5.33 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.19 | 2.36 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.16 | 1.92 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.13 | 1.74 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.43 | 3.38 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.16 | 1.76 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.24 | 3.44 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.02 | 2.37 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.25 | 4.84 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.55 | 5.02 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.27 | 2.05 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.13 | 1.03 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.24 | 2.24 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.37 | 3.02 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.29 | 2.43 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.28 | 2.55 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.54 | 4.98 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.53 | 4.84 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.48 | 4.20 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.20 | 1.92 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.12 | 1.73 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.16 | 1.77 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.29 | 2.38 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.21 | 2.23 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.46 | 4.10 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.39 | 5.29 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.38 | 5.35 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.58 | 5.22 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.13 | 0.85 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.08 | 0.36 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.15 | 0.99 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.14 | 1.02 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.27 | 2.05 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.13 | 0.79 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.09 | 0.94 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.02 | 0.05 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.12 | 0.74 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.18 | 1.63 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.07 | 0.29 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.07 | 0.73 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.39 | 3.06 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.47 | 4.09 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.47 | 4.37 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.62 | 5.47 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.22 | 4.60 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.62 | 4.94 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.09 | 0.80 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.14 | 1.06 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.22 | 2.00 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.37 | 3.11 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.35 | 3.27 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.38 | 3.50 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.46 | 4.39 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.49 | 4.56 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.49 | 4.34 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.97* |
| schedule_tuned | - | +4.35* |
| schedule_replay | ppo_res_e10 | +0.59 / -0.76* / -0.31 |
| schedule_replay | ppo_res_lstm | +2.01* / +3.05* / +3.33* |
| schedule_replay | ppo_ressched_e10 | +4.43* / +3.55* / +3.90* |
| discovery | ppo_res_e10 | -3.76* / -5.11* / -4.67* |
| discovery | ppo_res_lstm | -2.34* / -1.30* / -1.03 |
| discovery | ppo_ressched_e10 | +0.08 / -0.80* / -0.45 |
| feedback_det | ppo_res_e10 | +0.42 / +1.40* / +1.05* |
| feedback_det | ppo_res_lstm | +0.82 / -0.77 / -0.74 |
| feedback_det | ppo_ressched_e10 | -0.21 / +1.11* / +1.25 |
| feedback_sampled | ppo_res_e10 | +1.37* / +1.05* / -0.87* |
| feedback_sampled | ppo_res_lstm | -0.28 / +0.26 / -0.20 |
| feedback_sampled | ppo_ressched_e10 | +0.87* / +0.26 / +0.36 |
| noise | ppo_res_e10 | -0.83* / +0.78* / +1.27* |
| noise | ppo_res_lstm | +0.06 / -0.82 / -0.87 |
| noise | ppo_ressched_e10 | -1.08* / -0.04 / -0.61 |
| policy_mean | ppo_res_e10 | -0.19 / -0.68 / -0.05 |
| policy_mean | ppo_res_lstm | -0.02 / +1.00* / -0.25 |
| policy_mean | ppo_ressched_e10 | -0.10 / -0.99* / -0.30 |
| beyond_mean | ppo_res_e10 | +1.20* / +1.33* / +0.79 |
| beyond_mean | ppo_res_lstm | +2.86* / +1.27* / +2.84* |
| beyond_mean | ppo_ressched_e10 | +4.32* / +5.65* / +5.46* |
| vs_bar_det | ppo_res_e10 | -3.34* / -3.71* / -3.62* |
| vs_bar_det | ppo_res_lstm | -1.52* / -2.08* / -1.76* |
| vs_bar_det | ppo_ressched_e10 | -0.13 / +0.31 / +0.80 |
| vs_bar_sampled | ppo_res_e10 | -3.23* / -3.29* / -4.27* |
| vs_bar_sampled | ppo_res_lstm | -2.56* / -1.86* / -2.09* |
| vs_bar_sampled | ppo_ressched_e10 | -0.14 / -0.58 / -0.70 |
| vs_best10_det | ppo_res_e10 | -3.34* / -3.71* / -3.62* |
| vs_best10_det | ppo_res_lstm | -1.52* / -2.08* / -1.76* |
| vs_best10_det | ppo_ressched_e10 | -0.13 / +0.31 / +0.80 |
| total_det | ppo_res_e10 | +1.99* / +1.62* / +1.71* |
| total_det | ppo_res_lstm | +3.81* / +3.25* / +3.57* |
| total_det | ppo_ressched_e10 | +5.20* / +5.64* / +6.13* |
| partial_in_det | ppo_res_e10 | +0.20 / +0.38 / +0.50 |
| partial_in_det | ppo_res_lstm | +0.35 / -0.11 / -1.24* |
| partial_in_det | ppo_ressched_e10 | -0.29 / -0.05 / +0.61 |
| partial_rs_det | ppo_res_e10 | +0.64 / +0.84* / +0.09 |
| partial_rs_det | ppo_res_lstm | +1.01* / +0.12 / -0.30 |
| partial_rs_det | ppo_ressched_e10 | -0.45 / +0.32 / +0.87* |
| partial_in_sampled | ppo_res_e10 | +0.51 / +0.25 / +0.21 |
| partial_in_sampled | ppo_res_lstm | -0.57 / +1.10* / +0.30 |
| partial_in_sampled | ppo_ressched_e10 | -0.33 / +0.06 / +0.27 |
| partial_rs_sampled | ppo_res_e10 | +0.11 / +1.08* / -1.11* |
| partial_rs_sampled | ppo_res_lstm | -0.19 / +1.10 / +0.75 |
| partial_rs_sampled | ppo_ressched_e10 | +0.28 / -0.03 / +0.49 |
| vs_schedule_det | ppo_res_e10 | -3.34* / -3.71* / -3.62* |
| vs_schedule_det | ppo_res_lstm | -1.52* / -2.08* / -1.76* |
| vs_schedule_det | ppo_ressched_e10 | -0.13 / +0.31 / +0.80 |
| vs_schedule_sampled | ppo_res_e10 | -3.23* / -3.29* / -4.27* |
| vs_schedule_sampled | ppo_res_lstm | -2.56* / -1.86* / -2.09* |
| vs_schedule_sampled | ppo_ressched_e10 | -0.14 / -0.58 / -0.70 |
| event_clock | ppo_res_e10 | +0.29 / +1.45* / +1.04* |
| event_clock | ppo_res_lstm | -0.68 / -1.86* / -0.27 |
| event_clock | ppo_ressched_e10 | -0.18 / +0.76 / +0.27 |
| feedback_event_det | ppo_res_e10 | +0.13 / -0.04 / +0.00 |
| feedback_event_det | ppo_res_lstm | +1.50* / +1.09* / -0.47 |
| feedback_event_det | ppo_ressched_e10 | -0.03 / +0.35 / +0.98 |
| partial_in_event_det | ppo_res_e10 | -0.20 / +0.13 / -0.09 |
| partial_in_event_det | ppo_res_lstm | +0.69 / +0.30 / -0.41 |
| partial_in_event_det | ppo_ressched_e10 | +0.13 / -0.22 / +1.43* |
| partial_rs_event_det | ppo_res_e10 | -0.31 / -0.23 / +0.04 |
| partial_rs_event_det | ppo_res_lstm | +0.50 / +1.56* / +0.19 |
| partial_rs_event_det | ppo_ressched_e10 | +2.90* / +0.86* / +1.18* |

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
| R4det | ppo_ressched_e10_s3_tf | 0.72 | 7.21 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.80 | 7.62 |
| R4det | ppo_ressched_e10_s4_tf | 0.60 | 7.44 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.63 | 7.55 |
| R4det | ppo_ressched_e10_s5_tf | 0.78 | 7.36 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.68 | 6.73 |
| PRin | prin_ppo_res_e10_s3_tf | 0.77 | 6.37 |
| PRin | prin_ppo_res_e10_s4_tf | 0.72 | 6.69 |
| PRin | prin_ppo_res_e10_s5_tf | 0.87 | 7.12 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.78 | 6.61 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.73 | 6.68 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.90 | 6.95 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.80 | 7.45 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.48 | 6.79 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.37 | 6.14 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.73 | 6.77 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.75 | 6.16 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.82 | 6.49 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.82 | 7.23 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.83 | 7.25 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.88 | 6.95 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.75 | 7.12 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.57 | 6.85 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.42 | 7.28 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.82 | 7.22 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.87 | 6.94 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.85 | 7.15 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.87 | 7.61 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.72 | 6.17 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.80 | 6.51 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.67 | 6.00 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.62 | 6.91 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.67 | 7.23 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.78 | 6.71 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.90 | 7.47 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.70 | 5.85 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.73 | 7.05 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.80 | 6.17 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.93 | 7.80 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.68 | 6.76 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.42 | 6.94 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.75 | 7.52 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.80 | 6.98 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.85 | 6.93 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.80 | 6.84 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.73 | 6.88 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.83 | 7.33 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.83 | 7.09 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.87 | 7.52 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.55 | 7.35 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.77 | 7.16 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.83 | 7.27 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.80 | 6.86 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.67 | 6.39 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.80 | 7.18 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.70 | 6.14 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.85 | 7.26 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.77 | 7.00 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.57 | 6.72 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.65 | 6.17 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.80 | 6.69 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.77 | 6.70 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.88 | 7.35 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.75 | 6.80 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.78 | 7.40 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.92 | 7.30 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.63 | 6.52 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.47 | 6.93 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.40 | 7.04 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.87 | 6.65 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.83 | 6.77 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.90 | 6.95 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.85 | 6.47 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.78 | 5.73 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.82 | 6.08 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.72 | 7.06 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.47 | 7.34 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.30 | 7.07 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.80 | 6.69 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.83 | 7.07 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.85 | 7.11 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.87 | 7.09 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.77 | 6.50 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.85 | 6.43 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.78 | 7.24 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.50 | 6.67 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.50 | 6.98 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.87 | 6.93 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.73 | 5.98 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.75 | 6.48 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.77 | 6.22 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.68 | 6.10 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.88 | 7.27 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.72 | 6.53 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.63 | 6.65 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.72 | 6.73 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +3.99* |
| schedule_tuned | - | -0.61 |
| schedule_replay | ppo_res_e10 | -0.23 / +0.15 / +0.19 |
| schedule_replay | ppo_res_lstm | +0.17 / -0.43 / -0.50 |
| schedule_replay | ppo_ressched_e10 | +0.32 / -0.26 / +0.05 |
| discovery | ppo_res_e10 | +0.38 / +0.76 / +0.80 |
| discovery | ppo_res_lstm | +0.78 / +0.18 / +0.12 |
| discovery | ppo_ressched_e10 | +0.93 / +0.35 / +0.66 |
| feedback_det | ppo_res_e10 | +0.24 / +0.13 / -0.89 |
| feedback_det | ppo_res_lstm | -0.08 / +0.93 / +0.81 |
| feedback_det | ppo_ressched_e10 | -0.03 / +0.77 / +0.38 |
| feedback_sampled | ppo_res_e10 | -0.75 / +1.06 / +0.53 |
| feedback_sampled | ppo_res_lstm | +1.27* / +0.75 / -0.21 |
| feedback_sampled | ppo_ressched_e10 | +1.09* / +0.89* / +0.00 |
| noise | ppo_res_e10 | +0.24 / -1.09 / -0.64 |
| noise | ppo_res_lstm | -0.87 / -0.39 / +0.84 |
| noise | ppo_ressched_e10 | -0.71 / -0.02 / -0.25 |
| policy_mean | ppo_res_e10 | -0.27 / -0.15 / +0.03 |
| policy_mean | ppo_res_lstm | -0.46 / -1.20* / -0.85 |
| policy_mean | ppo_ressched_e10 | +0.13 / +0.41 / +0.15 |
| beyond_mean | ppo_res_e10 | +0.28 / +0.43 / -0.73 |
| beyond_mean | ppo_res_lstm | +0.54 / +1.70* / +1.15 |
| beyond_mean | ppo_ressched_e10 | +0.15 / +0.10 / +0.29 |
| vs_bar_det | ppo_res_e10 | +0.62 / +0.88 / -0.09 |
| vs_bar_det | ppo_res_lstm | +0.69 / +1.11* / +0.92 |
| vs_bar_det | ppo_ressched_e10 | +0.90 / +1.12* / +1.05* |
| vs_bar_sampled | ppo_res_e10 | -0.13 / +0.73 / +0.69 |
| vs_bar_sampled | ppo_res_lstm | +1.17* / +0.55 / +0.75 |
| vs_bar_sampled | ppo_ressched_e10 | +1.31* / +1.23* / +0.42 |
| vs_best10_det | ppo_res_e10 | +0.73 / +1.00 / +0.02 |
| vs_best10_det | ppo_res_lstm | +0.81 / +1.22* / +1.03 |
| vs_best10_det | ppo_ressched_e10 | +1.01 / +1.24* / +1.16* |
| total_det | ppo_res_e10 | +4.00* / +4.26* / +3.29* |
| total_det | ppo_res_lstm | +4.07* / +4.49* / +4.30* |
| total_det | ppo_ressched_e10 | +4.28* / +4.50* / +4.42* |
| partial_in_det | ppo_res_e10 | +0.57 / +0.51 / -0.89 |
| partial_in_det | ppo_res_lstm | +0.40 / +0.75 / +0.28 |
| partial_in_det | ppo_ressched_e10 | -0.24 / +0.65 / +1.22* |
| partial_rs_det | ppo_res_e10 | +0.22 / -0.27 / +0.38 |
| partial_rs_det | ppo_res_lstm | -0.04 / +1.26* / -0.56 |
| partial_rs_det | ppo_ressched_e10 | +0.45 / +0.50 / -0.15 |
| partial_in_sampled | ppo_res_e10 | -1.04* / +0.10 / -0.14 |
| partial_in_sampled | ppo_res_lstm | -0.12 / +0.69 / +0.56 |
| partial_in_sampled | ppo_ressched_e10 | +1.62* / +0.64 / -0.50 |
| partial_rs_sampled | ppo_res_e10 | -1.09 / +0.18 / +0.61 |
| partial_rs_sampled | ppo_res_lstm | +0.30 / +0.72 / -0.19 |
| partial_rs_sampled | ppo_ressched_e10 | +0.62 / +0.83* / +0.56 |
| vs_schedule_det | ppo_res_e10 | +0.62 / +0.88 / -0.09 |
| vs_schedule_det | ppo_res_lstm | +0.69 / +1.11* / +0.92 |
| vs_schedule_det | ppo_ressched_e10 | +0.90 / +1.12* / +1.05* |
| vs_schedule_sampled | ppo_res_e10 | -0.13 / +0.73 / +0.69 |
| vs_schedule_sampled | ppo_res_lstm | +1.17* / +0.55 / +0.75 |
| vs_schedule_sampled | ppo_ressched_e10 | +1.31* / +1.23* / +0.42 |
| event_clock | ppo_res_e10 | -0.00 / -0.37 / +0.24 |
| event_clock | ppo_res_lstm | -0.29 / +0.91 / +0.87 |
| event_clock | ppo_ressched_e10 | -0.73 / +0.27 / +0.07 |
| feedback_event_det | ppo_res_e10 | +0.24 / +0.50 / -1.13* |
| feedback_event_det | ppo_res_lstm | +0.21 / +0.02 / -0.07 |
| feedback_event_det | ppo_ressched_e10 | +0.70 / +0.50 / +0.32 |
| partial_in_event_det | ppo_res_e10 | +0.16 / +1.04 / -0.27 |
| partial_in_event_det | ppo_res_lstm | -0.22 / +0.17 / +0.28 |
| partial_in_event_det | ppo_ressched_e10 | +0.09 / +0.59 / +0.08 |
| partial_rs_event_det | ppo_res_e10 | -0.05 / +0.27 / -0.62 |
| partial_rs_event_det | ppo_res_lstm | +0.12 / +0.10 / +0.14 |
| partial_rs_event_det | ppo_ressched_e10 | -0.31 / +0.08 / +0.20 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.67 | 5.63 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.67 | 6.06 |
| R4det | ppo_ressched_e10_s4_tf | 0.54 | 5.90 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.62 | 6.30 |
| R4det | ppo_ressched_e10_s5_tf | 0.65 | 5.77 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.71 | 6.35 |
| PRin | prin_ppo_res_e10_s3_tf | 0.62 | 4.75 |
| PRin | prin_ppo_res_e10_s4_tf | 0.75 | 6.46 |
| PRin | prin_ppo_res_e10_s5_tf | 0.81 | 6.01 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.70 | 5.85 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.67 | 5.78 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.73 | 5.26 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.63 | 5.63 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.46 | 6.27 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.50 | 5.74 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.72 | 5.83 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.69 | 5.73 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.66 | 4.95 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.72 | 5.96 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.70 | 5.80 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.81 | 6.09 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.63 | 5.63 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.51 | 5.79 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.49 | 5.94 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.72 | 5.84 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.65 | 5.69 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.73 | 5.55 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.71 | 5.44 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.79 | 6.08 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.65 | 5.29 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.73 | 6.05 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.64 | 5.77 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.55 | 5.13 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.73 | 6.38 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.76 | 6.08 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.67 | 5.91 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.70 | 5.98 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.68 | 5.33 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.68 | 5.13 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.71 | 6.22 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.51 | 6.02 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.68 | 5.73 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.70 | 5.80 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.74 | 5.78 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.68 | 5.66 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.70 | 6.06 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.73 | 5.75 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.72 | 5.75 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.70 | 6.17 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.55 | 5.94 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.65 | 5.36 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.58 | 5.02 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.69 | 5.05 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.63 | 5.60 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.63 | 5.52 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.61 | 4.69 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.65 | 5.76 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.67 | 5.67 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.61 | 6.55 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.63 | 5.71 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.69 | 5.61 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.76 | 6.42 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.75 | 5.85 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.76 | 5.93 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.74 | 6.03 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.72 | 5.27 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.63 | 5.92 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.56 | 6.04 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.45 | 5.79 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.73 | 5.17 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.70 | 5.68 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.69 | 4.75 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.74 | 5.31 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.63 | 4.12 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.77 | 5.59 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.67 | 5.66 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.45 | 6.08 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.32 | 5.56 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.76 | 5.68 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.71 | 5.54 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.73 | 5.65 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.74 | 5.87 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.68 | 5.53 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.69 | 4.93 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.62 | 6.21 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.41 | 5.31 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.43 | 6.05 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.70 | 5.51 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.68 | 5.34 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.71 | 5.44 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.65 | 5.21 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.65 | 4.62 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.65 | 5.30 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.70 | 5.74 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.63 | 5.62 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.58 | 4.91 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.70* |
| schedule_tuned | - | +0.15 |
| schedule_replay | ppo_res_e10 | +0.16 / +0.03 / +0.14 |
| schedule_replay | ppo_res_lstm | +0.36 / +0.02 / -0.58 |
| schedule_replay | ppo_ressched_e10 | +0.69 / -0.20 / +0.54 |
| discovery | ppo_res_e10 | +0.01 / -0.12 / -0.01 |
| discovery | ppo_res_lstm | +0.21 / -0.13 / -0.73 |
| discovery | ppo_ressched_e10 | +0.54 / -0.35 / +0.39 |
| feedback_det | ppo_res_e10 | -0.43 / +0.83* / -0.02 |
| feedback_det | ppo_res_lstm | +0.10 / +0.25 / +0.42 |
| feedback_det | ppo_ressched_e10 | -0.58 / +0.58 / -0.28 |
| feedback_sampled | ppo_res_e10 | -0.03 / +0.88 / -0.31 |
| feedback_sampled | ppo_res_lstm | +0.22 / +0.73 / +0.38 |
| feedback_sampled | ppo_ressched_e10 | +0.32 / +0.68 / +1.44* |
| noise | ppo_res_e10 | -0.17 / -0.20 / -0.22 |
| noise | ppo_res_lstm | -0.66 / -0.91 / +0.37 |
| noise | ppo_ressched_e10 | -0.47 / +0.31 / -1.14* |
| policy_mean | ppo_res_e10 | -0.34 / +0.17 / -0.76 |
| policy_mean | ppo_res_lstm | -0.20 / -1.39* / +0.08 |
| policy_mean | ppo_ressched_e10 | +0.14 / +0.56 / +0.05 |
| beyond_mean | ppo_res_e10 | +0.08 / +0.69 / +0.89 |
| beyond_mean | ppo_res_lstm | +0.65 / +1.65* / -0.24 |
| beyond_mean | ppo_ressched_e10 | -0.03 / -0.18 / +0.20 |
| vs_bar_det | ppo_res_e10 | -0.42 / +0.71* / -0.03 |
| vs_bar_det | ppo_res_lstm | +0.30 / +0.11 / -0.31 |
| vs_bar_det | ppo_ressched_e10 | -0.04 / +0.23 / +0.10 |
| vs_bar_sampled | ppo_res_e10 | -0.18 / +0.56 / -0.54 |
| vs_bar_sampled | ppo_res_lstm | -0.23 / -0.32 / +0.01 |
| vs_bar_sampled | ppo_ressched_e10 | +0.40 / +0.63 / +0.68* |
| vs_best10_det | ppo_res_e10 | -0.34 / +0.79 / +0.05 |
| vs_best10_det | ppo_res_lstm | +0.38 / +0.19 / -0.24 |
| vs_best10_det | ppo_ressched_e10 | +0.04 / +0.31 / +0.18 |
| total_det | ppo_res_e10 | +1.44* / +2.57* / +1.83* |
| total_det | ppo_res_lstm | +2.16* / +1.97* / +1.54* |
| total_det | ppo_ressched_e10 | +1.82* / +2.09* / +1.96* |
| partial_in_det | ppo_res_e10 | +0.50 / -0.09 / -0.38 |
| partial_in_det | ppo_res_lstm | +0.12 / -0.00 / +0.10 |
| partial_in_det | ppo_ressched_e10 | +0.00 / -0.37 / +0.03 |
| partial_rs_det | ppo_res_e10 | -1.13* / +0.29 / -0.27 |
| partial_rs_det | ppo_res_lstm | -0.01 / +0.45 / +0.22 |
| partial_rs_det | ppo_ressched_e10 | -0.59 / -0.12 / +0.03 |
| partial_in_sampled | ppo_res_e10 | -0.36 / +0.53 / -0.43 |
| partial_in_sampled | ppo_res_lstm | -0.01 / -0.73 / +0.39 |
| partial_in_sampled | ppo_ressched_e10 | +0.01 / +0.52 / +1.22* |
| partial_rs_sampled | ppo_res_e10 | +0.46 / +1.17* / -0.48 |
| partial_rs_sampled | ppo_res_lstm | -0.09 / +0.65 / -0.08 |
| partial_rs_sampled | ppo_ressched_e10 | +0.40 / -0.25 / +0.64 |
| vs_schedule_det | ppo_res_e10 | -0.42 / +0.71* / -0.03 |
| vs_schedule_det | ppo_res_lstm | +0.30 / +0.11 / -0.31 |
| vs_schedule_det | ppo_ressched_e10 | -0.04 / +0.23 / +0.10 |
| vs_schedule_sampled | ppo_res_e10 | -0.18 / +0.56 / -0.54 |
| vs_schedule_sampled | ppo_res_lstm | -0.23 / -0.32 / +0.01 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.40 / +0.63 / +0.68* |
| event_clock | ppo_res_e10 | -0.07 / +0.88 / +0.20 |
| event_clock | ppo_res_lstm | +0.06 / +0.50 / +0.33 |
| event_clock | ppo_ressched_e10 | -0.29 / +0.73* / -0.26 |
| feedback_event_det | ppo_res_e10 | -0.36 / -0.05 / -0.22 |
| feedback_event_det | ppo_res_lstm | +0.04 / -0.25 / +0.09 |
| feedback_event_det | ppo_ressched_e10 | -0.29 / -0.15 / -0.02 |
| partial_in_event_det | ppo_res_e10 | -0.59 / +0.65 / +0.69 |
| partial_in_event_det | ppo_res_lstm | +0.01 / -0.03 / -0.74 |
| partial_in_event_det | ppo_ressched_e10 | +0.00 / +0.10 / -0.18 |
| partial_rs_event_det | ppo_res_e10 | -0.55 / +0.59 / -0.03 |
| partial_rs_event_det | ppo_res_lstm | -0.09 / +0.03 / -0.40 |
| partial_rs_event_det | ppo_ressched_e10 | -0.54 / -0.04 / +0.41 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.94 | 7.52 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.93 | 7.44 |
| R4det | ppo_ressched_e10_s4_tf | 0.90 | 7.20 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.91 | 7.45 |
| R4det | ppo_ressched_e10_s5_tf | 0.97 | 7.76 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.92 | 7.41 |
| PRin | prin_ppo_res_e10_s3_tf | 0.46 | 3.84 |
| PRin | prin_ppo_res_e10_s4_tf | 0.53 | 4.53 |
| PRin | prin_ppo_res_e10_s5_tf | 0.54 | 5.07 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.53 | 4.25 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.74 | 5.90 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.23 | 1.71 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.86 | 6.87 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.95 | 7.60 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.96 | 7.68 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.57 | 5.53 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.54 | 4.64 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.54 | 4.94 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.60 | 4.97 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.70 | 5.58 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.56 | 4.79 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.86 | 6.83 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.57 | 4.43 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.89 | 7.10 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.41 | 3.89 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.45 | 4.25 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.40 | 4.68 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.41 | 4.39 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.61 | 5.19 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.25 | 2.27 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.85 | 6.79 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.89 | 7.35 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.96 | 7.68 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.08 | 2.20 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.21 | 2.19 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.46 | 4.66 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.60 | 4.78 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.76 | 6.06 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.24 | 1.75 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.91 | 7.28 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.90 | 7.19 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.66 | 5.16 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.41 | 3.94 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.15 | 3.06 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.57 | 5.41 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.46 | 5.09 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.79 | 6.50 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.60 | 4.85 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.14 | 4.03 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | -0.59 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.95 | 7.83 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.38 | 5.07 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.29 | 3.22 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.21 | 4.20 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.40 | 3.63 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.56 | 4.77 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.32 | 2.82 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.83 | 6.67 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.65 | 5.22 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.68 | 5.45 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.56 | 4.87 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.52 | 4.12 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.54 | 4.94 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.69 | 5.49 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.72 | 5.80 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.59 | 4.76 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.91 | 7.28 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.92 | 7.36 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.99 | 7.92 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.05 | 0.08 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.16 | 1.11 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.39 | 3.01 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.09 | 1.46 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.30 | 2.28 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.22 | 1.57 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.15 | 0.95 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.06 | 0.07 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.06 | 0.26 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.09 | 1.47 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.21 | 1.79 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.50 | 4.34 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.30 | 2.28 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.70 | 5.58 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.40 | 3.09 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.70 | 5.70 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.91 | 7.27 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.58 | 4.54 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.30 | 3.42 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.33 | 3.34 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.30 | 3.53 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.42 | 3.98 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.67 | 5.68 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.34 | 2.82 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.64 | 5.14 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.76 | 6.00 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.79 | 6.42 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.86* |
| schedule_tuned | - | +5.22* |
| schedule_replay | ppo_res_e10 | -0.83 / -0.51 / +2.05* |
| schedule_replay | ppo_res_lstm | -0.01 / +3.28* / +0.80 |
| schedule_replay | ppo_ressched_e10 | +3.40* / +4.97* / +2.24* |
| discovery | ppo_res_e10 | -6.05* / -5.73* / -3.18* |
| discovery | ppo_res_lstm | -5.24* / -1.94* / -4.43* |
| discovery | ppo_ressched_e10 | -1.82* / -0.25 / -2.98* |
| feedback_det | ppo_res_e10 | +4.16* / +3.39* / +1.46* |
| feedback_det | ppo_res_lstm | +2.34* / -0.14 / +1.31* |
| feedback_det | ppo_ressched_e10 | +1.82* / -0.07 / +3.22* |
| feedback_sampled | ppo_res_e10 | +1.36* / +1.82* / +1.15* |
| feedback_sampled | ppo_res_lstm | +0.59 / +0.00 / +1.58* |
| feedback_sampled | ppo_ressched_e10 | +2.30* / +1.45* / +1.00* |
| noise | ppo_res_e10 | +1.95* / +1.55* / -0.81 |
| noise | ppo_res_lstm | +1.69* / +0.10 / -0.27 |
| noise | ppo_ressched_e10 | -0.56 / -1.27* / +1.88* |
| policy_mean | ppo_res_e10 | -2.22* / -1.19* / +0.72 |
| policy_mean | ppo_res_lstm | -0.83 / -0.01 / -0.73 |
| policy_mean | ppo_ressched_e10 | -1.34* / -2.23* / -2.04* |
| beyond_mean | ppo_res_e10 | +5.56* / +4.07* / +2.80* |
| beyond_mean | ppo_res_lstm | +3.16* / +3.16* / +2.83* |
| beyond_mean | ppo_ressched_e10 | +6.57* / +7.13* / +7.50* |
| vs_bar_det | ppo_res_e10 | -1.89* / -2.34* / -1.71* |
| vs_bar_det | ppo_res_lstm | -2.90* / -2.08* / -3.12* |
| vs_bar_det | ppo_ressched_e10 | +0.00 / -0.32 / +0.24 |
| vs_bar_sampled | ppo_res_e10 | -2.74* / -2.37* / -2.85* |
| vs_bar_sampled | ppo_res_lstm | -2.95* / -1.84* / -3.12* |
| vs_bar_sampled | ppo_ressched_e10 | -0.08 / -0.07 / -0.11 |
| vs_best10_det | ppo_res_e10 | -1.81* / -2.26* / -1.63* |
| vs_best10_det | ppo_res_lstm | -2.82* / -2.00* / -3.04* |
| vs_best10_det | ppo_ressched_e10 | +0.08 / -0.24 / +0.32 |
| total_det | ppo_res_e10 | +6.20* / +5.75* / +6.38* |
| total_det | ppo_res_lstm | +5.19* / +6.01* / +4.97* |
| total_det | ppo_ressched_e10 | +8.09* / +7.77* / +8.33* |
| partial_in_det | ppo_res_e10 | +1.79* / +0.65 / +0.74 |
| partial_in_det | ppo_res_lstm | +0.37 / -0.46 / +2.69* |
| partial_in_det | ppo_ressched_e10 | +0.65* / -0.40 / +0.08 |
| partial_rs_det | ppo_res_e10 | +3.43* / +2.98* / +1.15* |
| partial_rs_det | ppo_res_lstm | -0.16 / -0.62 / +2.65* |
| partial_rs_det | ppo_ressched_e10 | +0.24 / +0.01 / +2.60* |
| partial_in_sampled | ppo_res_e10 | +0.90* / +0.90 / -0.01 |
| partial_in_sampled | ppo_res_lstm | +0.18 / +0.49 / +2.13* |
| partial_in_sampled | ppo_ressched_e10 | +0.65* / +0.11 / -0.27 |
| partial_rs_sampled | ppo_res_e10 | -0.29 / +1.93* / +0.47 |
| partial_rs_sampled | ppo_res_lstm | +0.94 / +0.91 / +1.58* |
| partial_rs_sampled | ppo_ressched_e10 | +0.77* / +2.23* / +1.96* |
| vs_schedule_det | ppo_res_e10 | -1.89* / -2.34* / -1.71* |
| vs_schedule_det | ppo_res_lstm | -2.90* / -2.08* / -3.12* |
| vs_schedule_det | ppo_ressched_e10 | +0.00 / -0.32 / +0.24 |
| vs_schedule_sampled | ppo_res_e10 | -2.74* / -2.37* / -2.85* |
| vs_schedule_sampled | ppo_res_lstm | -2.95* / -1.84* / -3.12* |
| vs_schedule_sampled | ppo_ressched_e10 | -0.08 / -0.07 / -0.11 |
| event_clock | ppo_res_e10 | +3.40* / +2.33* / +0.59 |
| event_clock | ppo_res_lstm | +3.21* / +0.22 / +1.66* |
| event_clock | ppo_ressched_e10 | +1.58* / +0.09 / +3.38* |
| feedback_event_det | ppo_res_e10 | +0.77 / +1.06 / +0.87 |
| feedback_event_det | ppo_res_lstm | -0.87 / -0.36 / -0.36 |
| feedback_event_det | ppo_ressched_e10 | +0.24 / -0.16 / -0.16 |
| partial_in_event_det | ppo_res_e10 | +0.10 / +0.54 / +0.87 |
| partial_in_event_det | ppo_res_lstm | -0.35 / -0.14 / -0.39 |
| partial_in_event_det | ppo_ressched_e10 | +0.69* / +2.77* / +0.66* |
| partial_rs_event_det | ppo_res_e10 | +1.69* / +2.12* / +0.40 |
| partial_rs_event_det | ppo_res_lstm | -0.47 / -1.06* / -0.45 |
| partial_rs_event_det | ppo_ressched_e10 | +3.49* / +7.79* / -0.07 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.86 | 7.39 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.87 | 7.59 |
| R4det | ppo_ressched_e10_s4_tf | 0.78 | 7.42 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.79 | 7.27 |
| R4det | ppo_ressched_e10_s5_tf | 0.77 | 7.22 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.86 | 7.52 |
| PRin | prin_ppo_res_e10_s3_tf | 0.70 | 6.31 |
| PRin | prin_ppo_res_e10_s4_tf | 0.68 | 6.64 |
| PRin | prin_ppo_res_e10_s5_tf | 0.64 | 6.56 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.77 | 6.97 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.77 | 6.81 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.81 | 6.97 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.69 | 6.44 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.68 | 6.65 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.74 | 6.84 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.81 | 7.19 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.67 | 7.29 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.73 | 7.14 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.82 | 7.23 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.74 | 6.70 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.69 | 6.23 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.82 | 7.18 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.77 | 7.31 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.88 | 7.58 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.71 | 6.86 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.68 | 6.65 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.62 | 6.26 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.68 | 6.80 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.61 | 5.93 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.62 | 5.94 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.75 | 6.94 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.65 | 6.70 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.64 | 6.32 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.84 | 7.50 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.80 | 7.43 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.77 | 7.12 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.77 | 6.84 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.86 | 7.25 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.70 | 6.33 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.79 | 7.50 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.89 | 7.61 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.79 | 7.36 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.77 | 7.20 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.66 | 7.24 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.13 | 6.26 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.83 | 7.15 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.81 | 6.93 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.78 | 7.00 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.88 | 7.64 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.80 | 7.49 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.73 | 7.24 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.69 | 7.20 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.65 | 6.85 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.38 | 6.37 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.72 | 6.72 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.72 | 6.73 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.58 | 5.90 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.80 | 7.33 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.79 | 7.36 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.69 | 6.81 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.81 | 7.04 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.68 | 7.36 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.74 | 7.23 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.81 | 7.40 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.75 | 6.70 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.69 | 6.26 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.82 | 7.22 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.77 | 7.31 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.83 | 7.39 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.54 | 6.16 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.65 | 6.10 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.54 | 6.05 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.61 | 5.97 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.75 | 6.72 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.61 | 5.96 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.69 | 6.31 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.62 | 6.22 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.56 | 5.98 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.50 | 5.87 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.65 | 6.42 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.63 | 6.39 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.80 | 7.15 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.77 | 6.81 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.77 | 6.87 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.79 | 7.22 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.73 | 6.71 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.71 | 6.47 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.62 | 6.67 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.76 | 7.12 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.65 | 6.53 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.70 | 6.68 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.63 | 6.11 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.63 | 6.19 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.73 | 6.80 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.67 | 6.82 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.71 | 6.62 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.89* |
| schedule_tuned | - | +0.28 |
| schedule_replay | ppo_res_e10 | -0.91* / -0.35 / -0.39 |
| schedule_replay | ppo_res_lstm | +0.37 / +0.03 / +0.09 |
| schedule_replay | ppo_ressched_e10 | +0.44 / -0.07 / -0.31 |
| discovery | ppo_res_e10 | -1.19* / -0.63 / -0.67* |
| discovery | ppo_res_lstm | +0.09 / -0.25 / -0.19 |
| discovery | ppo_ressched_e10 | +0.16 / -0.35 / -0.59 |
| feedback_det | ppo_res_e10 | +1.48* / +0.89* / +0.94* |
| feedback_det | ppo_res_lstm | +0.27 / +0.47 / -0.18 |
| feedback_det | ppo_ressched_e10 | +0.17 / +0.71* / +0.75* |
| feedback_sampled | ppo_res_e10 | +0.29 / +0.22 / +1.10* |
| feedback_sampled | ppo_res_lstm | +0.43* / +0.69* / +0.56 |
| feedback_sampled | ppo_ressched_e10 | +0.79* / +0.45 / +0.90* |
| noise | ppo_res_e10 | +0.80* / +0.69* / +0.14 |
| noise | ppo_res_lstm | -0.47* / -0.71* / -0.68* |
| noise | ppo_ressched_e10 | -0.42 / +0.11 / +0.15 |
| policy_mean | ppo_res_e10 | -0.62* / -0.68 / -0.73* |
| policy_mean | ppo_res_lstm | -0.80* / -0.06 / -0.82* |
| policy_mean | ppo_ressched_e10 | -0.47 / -0.56 / -0.80* |
| beyond_mean | ppo_res_e10 | +1.20* / +1.22* / +1.28* |
| beyond_mean | ppo_res_lstm | +1.45* / +0.56* / +0.73* |
| beyond_mean | ppo_ressched_e10 | +1.08* / +1.20* / +1.23* |
| vs_bar_det | ppo_res_e10 | +0.58* / +0.54* / +0.55* |
| vs_bar_det | ppo_res_lstm | +0.64* / +0.50 / -0.08 |
| vs_bar_det | ppo_ressched_e10 | +0.61* / +0.64* / +0.44 |
| vs_bar_sampled | ppo_res_e10 | +0.18 / +0.55 / +0.84* |
| vs_bar_sampled | ppo_res_lstm | +0.33 / +0.01 / -0.02 |
| vs_bar_sampled | ppo_ressched_e10 | +0.81* / +0.49 / +0.74* |
| vs_best10_det | ppo_res_e10 | +0.31 / +0.27 / +0.29 |
| vs_best10_det | ppo_res_lstm | +0.37 / +0.23 / -0.35 |
| vs_best10_det | ppo_ressched_e10 | +0.35 / +0.37 / +0.17 |
| total_det | ppo_res_e10 | +3.47* / +3.43* / +3.45* |
| total_det | ppo_res_lstm | +3.53* / +3.40* / +2.81* |
| total_det | ppo_ressched_e10 | +3.51* / +3.53* / +3.33* |
| partial_in_det | ppo_res_e10 | +1.05* / +0.67* / +0.77* |
| partial_in_det | ppo_res_lstm | +0.45 / +0.47 / -0.28 |
| partial_in_det | ppo_ressched_e10 | +0.95* / +0.77* / +0.37 |
| partial_rs_det | ppo_res_e10 | -0.15 / -0.11 / +0.21 |
| partial_rs_det | ppo_res_lstm | +0.58* / +0.04 / +0.36 |
| partial_rs_det | ppo_ressched_e10 | -0.10 / -0.19 / -0.15 |
| partial_in_sampled | ppo_res_e10 | +0.11 / +0.69* / +1.37* |
| partial_in_sampled | ppo_res_lstm | +0.32 / +0.86* / +0.82* |
| partial_in_sampled | ppo_ressched_e10 | +0.65* / +0.57* / +1.20* |
| partial_rs_sampled | ppo_res_e10 | -0.24 / +0.48* / +1.26* |
| partial_rs_sampled | ppo_res_lstm | +0.39 / +0.06 / +0.86* |
| partial_rs_sampled | ppo_ressched_e10 | +0.26 / -0.09 / +0.71* |
| vs_schedule_det | ppo_res_e10 | +0.30 / +0.26 / +0.27 |
| vs_schedule_det | ppo_res_lstm | +0.36 / +0.22 / -0.36 |
| vs_schedule_det | ppo_ressched_e10 | +0.33 / +0.36 / +0.16 |
| vs_schedule_sampled | ppo_res_e10 | -0.10 / +0.27 / +0.56* |
| vs_schedule_sampled | ppo_res_lstm | +0.05 / -0.27 / -0.30 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.53* / +0.21 / +0.46* |
| event_clock | ppo_res_e10 | +1.16* / +0.93* / +0.84* |
| event_clock | ppo_res_lstm | +0.25 / -0.12 / -0.62 |
| event_clock | ppo_ressched_e10 | -0.00 / +0.60* / +0.92* |
| feedback_event_det | ppo_res_e10 | +0.32 / -0.04 / +0.11 |
| feedback_event_det | ppo_res_lstm | +0.02 / +0.59 / +0.44 |
| feedback_event_det | ppo_ressched_e10 | +0.18 / +0.10 / -0.17 |
| partial_in_event_det | ppo_res_e10 | +0.17 / +0.03 / +0.20 |
| partial_in_event_det | ppo_res_lstm | +0.19 / +0.59* / +0.46 |
| partial_in_event_det | ppo_ressched_e10 | +0.21 / +0.10 / -0.36* |
| partial_rs_event_det | ppo_res_e10 | +0.15 / +0.08 / +1.08* |
| partial_rs_event_det | ppo_res_lstm | +0.27 / +0.35 / -0.31 |
| partial_rs_event_det | ppo_ressched_e10 | -0.25 / -0.07 / -0.02 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.98 | 7.98 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.97 | 7.99 |
| R4det | ppo_ressched_e10_s4_tf | 0.98 | 7.97 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.97 | 7.93 |
| R4det | ppo_ressched_e10_s5_tf | 0.97 | 7.92 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.94 | 7.92 |
| PRin | prin_ppo_res_e10_s3_tf | 0.98 | 7.95 |
| PRin | prin_ppo_res_e10_s4_tf | 0.94 | 7.84 |
| PRin | prin_ppo_res_e10_s5_tf | 0.98 | 7.98 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.99 | 7.99 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.98 | 7.97 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.95 | 7.87 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.98 | 7.98 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.96 | 7.86 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.98 | 7.94 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.99 | 7.99 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.96 | 7.88 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.94 | 7.86 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.99 | 7.98 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.97 | 7.96 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.93 | 7.89 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.97 | 7.97 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.97 | 7.97 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.97 | 7.90 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.97 | 7.98 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.95 | 7.86 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.94 | 7.93 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.94 | 7.86 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.95 | 7.86 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.97 | 7.95 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.97 | 7.94 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.94 | 7.85 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.99 | 7.99 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.95 | 7.97 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.95 | 7.93 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.88 | 7.62 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.99 | 8.00 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.95 | 7.87 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.94 | 7.88 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.89 | 7.78 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.96 | 7.91 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.95 | 7.95 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.99 | 7.99 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.95 | 7.95 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.96 | 7.90 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.98 | 7.98 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.97 | 7.94 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.88 | 7.79 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.98 | 7.96 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.96 | 7.93 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.97 | 7.87 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.90 | 7.90 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.93 | 7.90 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.90 | 7.83 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.97 | 7.97 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.97 | 7.90 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.94 | 7.92 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.95 | 7.91 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.96 | 7.89 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.96 | 7.95 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.99 | 7.99 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.95 | 7.87 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.94 | 7.95 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.98 | 7.96 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.97 | 7.95 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.99 | 7.98 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.98 | 7.97 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.98 | 7.98 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.96 | 7.88 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.88 | 7.78 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.89 | 7.92 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.92 | 7.91 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.94 | 7.88 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.93 | 7.90 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.94 | 7.91 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.90 | 7.84 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.88 | 7.77 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.89 | 7.66 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.95 | 7.92 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.89 | 7.75 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.95 | 7.85 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.99 | 7.99 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.96 | 7.91 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.84 | 7.70 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.92 | 7.80 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.94 | 7.85 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.98 | 7.95 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.92 | 7.83 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.90 | 7.79 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.87 | 7.75 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.92 | 7.90 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.96 | 7.94 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.87 | 7.80 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.98 | 7.97 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.93 | 7.83 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.98 | 7.96 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.25* |
| schedule_tuned | - | +0.06 |
| schedule_replay | ppo_res_e10 | +0.05 / -0.12 / -0.02 |
| schedule_replay | ppo_res_lstm | +0.12* / +0.04 / -0.18 |
| schedule_replay | ppo_ressched_e10 | -0.07 / -0.03 / +0.08 |
| discovery | ppo_res_e10 | -0.00 / -0.17* / -0.07 |
| discovery | ppo_res_lstm | +0.06 / -0.01 / -0.23* |
| discovery | ppo_ressched_e10 | -0.12 / -0.08 / +0.03 |
| feedback_det | ppo_res_e10 | +0.08* / +0.21* / -0.06 |
| feedback_det | ppo_res_lstm | +0.01 / +0.03 / +0.30* |
| feedback_det | ppo_ressched_e10 | +0.17* / +0.12* / -0.04 |
| feedback_sampled | ppo_res_e10 | +0.16* / +0.10 / +0.22* |
| feedback_sampled | ppo_res_lstm | -0.00 / -0.11 / +0.12 |
| feedback_sampled | ppo_ressched_e10 | +0.02 / +0.10 / -0.04 |
| noise | ppo_res_e10 | -0.09 / +0.03 / -0.11 |
| noise | ppo_res_lstm | -0.09* / +0.03 / +0.10 |
| noise | ppo_ressched_e10 | +0.17* / -0.01 / +0.01 |
| policy_mean | ppo_res_e10 | -0.09 / +0.05 / +0.03 |
| policy_mean | ppo_res_lstm | +0.00 / +0.02 / +0.04 |
| policy_mean | ppo_ressched_e10 | -0.03 / -0.10 / -0.21 |
| beyond_mean | ppo_res_e10 | +0.22* / +0.04 / -0.11 |
| beyond_mean | ppo_res_lstm | +0.12* / +0.05 / +0.08* |
| beyond_mean | ppo_ressched_e10 | +0.13* / +0.20* / +0.26 |
| vs_bar_det | ppo_res_e10 | +0.13* / +0.09 / -0.08 |
| vs_bar_det | ppo_res_lstm | +0.13* / +0.08 / +0.12* |
| vs_bar_det | ppo_ressched_e10 | +0.10 / +0.10 / +0.04 |
| vs_bar_sampled | ppo_res_e10 | +0.12* / +0.01 / +0.10 |
| vs_bar_sampled | ppo_res_lstm | +0.02 / -0.04 / +0.04 |
| vs_bar_sampled | ppo_ressched_e10 | +0.11* / +0.06 / +0.04 |
| vs_best10_det | ppo_res_e10 | +0.13* / +0.09 / -0.08 |
| vs_best10_det | ppo_res_lstm | +0.13* / +0.08 / +0.12* |
| vs_best10_det | ppo_ressched_e10 | +0.10 / +0.10 / +0.04 |
| total_det | ppo_res_e10 | +1.38* / +1.34* / +1.17* |
| total_det | ppo_res_lstm | +1.38* / +1.33* / +1.37* |
| total_det | ppo_ressched_e10 | +1.35* / +1.35* / +1.29* |
| partial_in_det | ppo_res_e10 | +0.05 / +0.12 / -0.19* |
| partial_in_det | ppo_res_lstm | +0.01 / -0.02 / +0.12* |
| partial_in_det | ppo_ressched_e10 | -0.01 / +0.11 / -0.02 |
| partial_rs_det | ppo_res_e10 | +0.03* / +0.04 / +0.17* |
| partial_rs_det | ppo_res_lstm | +0.00 / +0.08 / +0.12* |
| partial_rs_det | ppo_ressched_e10 | +0.19* / +0.06 / -0.03 |
| partial_in_sampled | ppo_res_e10 | +0.01 / +0.02 / +0.04 |
| partial_in_sampled | ppo_res_lstm | +0.03 / -0.03 / -0.04 |
| partial_in_sampled | ppo_ressched_e10 | +0.04 / +0.08 / -0.08* |
| partial_rs_sampled | ppo_res_e10 | +0.09* / -0.01 / +0.14* |
| partial_rs_sampled | ppo_res_lstm | -0.07 / -0.07 / -0.01 |
| partial_rs_sampled | ppo_ressched_e10 | +0.07 / +0.04 / -0.03 |
| vs_schedule_det | ppo_res_e10 | +0.07 / +0.04 / -0.14 |
| vs_schedule_det | ppo_res_lstm | +0.07 / +0.02 / +0.07 |
| vs_schedule_det | ppo_ressched_e10 | +0.05 / +0.04 / -0.01 |
| vs_schedule_sampled | ppo_res_e10 | +0.06 / -0.04 / +0.04 |
| vs_schedule_sampled | ppo_res_lstm | -0.03 / -0.09 / -0.01 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.06 / +0.00 / -0.01 |
| event_clock | ppo_res_e10 | +0.07 / +0.11 / +0.09 |
| event_clock | ppo_res_lstm | -0.03 / +0.03 / +0.29* |
| event_clock | ppo_ressched_e10 | +0.17* / +0.13 / -0.07 |
| feedback_event_det | ppo_res_e10 | +0.01 / +0.10 / -0.15 |
| feedback_event_det | ppo_res_lstm | +0.04 / +0.00 / +0.01 |
| feedback_event_det | ppo_ressched_e10 | +0.00 / -0.01 / +0.03 |
| partial_in_event_det | ppo_res_e10 | +0.01 / +0.09 / -0.06 |
| partial_in_event_det | ppo_res_lstm | +0.02 / -0.01 / +0.10* |
| partial_in_event_det | ppo_ressched_e10 | +0.00 / -0.00 / +0.02 |
| partial_rs_event_det | ppo_res_e10 | +0.01 / +0.01 / -0.11 |
| partial_rs_event_det | ppo_res_lstm | +0.02 / +0.01 / +0.21* |
| partial_rs_event_det | ppo_ressched_e10 | +0.01 / +0.04 / +0.05 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 1.04 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 0.99 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 1.03 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 0.95 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 1.01 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 1.00 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | 0.97 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | 0.99 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | 0.96 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | 0.90 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | 0.95 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | 1.01 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | 0.88 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | 0.99 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | 1.03 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | 0.97 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | 1.01 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | 0.99 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | 0.89 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | 1.02 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | 1.03 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | 0.98 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | 0.93 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | 1.05 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | 0.95 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | 0.95 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | 0.92 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | 0.92 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | 0.94 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | 0.95 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | 0.92 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | 0.91 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | 0.90 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | 1.00 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | 0.96 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | 1.08 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | 0.87 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | 0.97 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | 1.01 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | 0.92 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | 0.96 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | 1.06 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | 1.00 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | 1.01 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | 0.99 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | 0.90 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | 0.98 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | 1.06 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | 0.95 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | 0.98 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | 1.01 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | 0.98 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | 0.94 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | 0.96 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | 0.88 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | 0.95 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | 0.90 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | 0.90 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | 0.99 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | 1.05 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | 0.98 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | 1.01 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | 0.99 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | 0.92 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | 1.01 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | 1.05 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | 1.05 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | 0.91 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | 1.06 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.86 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.82 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.83 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.62 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.73 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.71 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | 0.63 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | 0.62 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | 0.76 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.96 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.97 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.96 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.77 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.97 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 1.02 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | 0.91 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 0.98 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 1.02 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.91 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.91 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.87 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.90 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.86 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 0.94 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.52* |
| schedule_tuned | - | +0.21* |
| schedule_replay | ppo_res_e10 | +0.19* / +0.20* / +0.19* |
| schedule_replay | ppo_res_lstm | +0.00 / +0.20* / +0.25* |
| schedule_replay | ppo_ressched_e10 | +0.14* / +0.22* / +0.25* |
| discovery | ppo_res_e10 | -0.02 / -0.01 / -0.02 |
| discovery | ppo_res_lstm | -0.21* / -0.00 / +0.04 |
| discovery | ppo_ressched_e10 | -0.07 / +0.01 / +0.04 |
| feedback_det | ppo_res_e10 | +0.03 / -0.01 / +0.04 |
| feedback_det | ppo_res_lstm | +0.23* / -0.00 / -0.00 |
| feedback_det | ppo_ressched_e10 | +0.13* / +0.05 / -0.01 |
| feedback_sampled | ppo_res_e10 | +0.11* / +0.08 / +0.14* |
| feedback_sampled | ppo_res_lstm | +0.07 / +0.12* / +0.05 |
| feedback_sampled | ppo_ressched_e10 | +0.10* / +0.09* / +0.06 |
| noise | ppo_res_e10 | -0.05 / -0.08 / -0.05 |
| noise | ppo_res_lstm | +0.10* / -0.07 / -0.13* |
| noise | ppo_ressched_e10 | -0.02 / -0.12* / -0.08 |
| policy_mean | ppo_res_e10 | +0.09 / +0.05 / +0.06 |
| policy_mean | ppo_res_lstm | -0.14* / -0.03 / -0.05 |
| policy_mean | ppo_ressched_e10 | -0.14* / -0.15* / -0.01 |
| beyond_mean | ppo_res_e10 | +0.13* / +0.13* / +0.16* |
| beyond_mean | ppo_res_lstm | +0.38* / +0.24* / +0.30* |
| beyond_mean | ppo_ressched_e10 | +0.40* / +0.41* / +0.25* |
| vs_bar_det | ppo_res_e10 | +0.01 / -0.03 / +0.02 |
| vs_bar_det | ppo_res_lstm | +0.02 / -0.01 / +0.04 |
| vs_bar_det | ppo_ressched_e10 | +0.06 / +0.05 / +0.03 |
| vs_bar_sampled | ppo_res_e10 | +0.05 / -0.01 / +0.07 |
| vs_bar_sampled | ppo_res_lstm | -0.04 / +0.05 / -0.03 |
| vs_bar_sampled | ppo_ressched_e10 | +0.01 / -0.03 / +0.02 |
| vs_best10_det | ppo_res_e10 | +0.08 / +0.04 / +0.08* |
| vs_best10_det | ppo_res_lstm | +0.09 / +0.06 / +0.10* |
| vs_best10_det | ppo_ressched_e10 | +0.12* / +0.12* / +0.10 |
| total_det | ppo_res_e10 | +0.74* / +0.70* / +0.74* |
| total_det | ppo_res_lstm | +0.75* / +0.72* / +0.77* |
| total_det | ppo_ressched_e10 | +0.78* / +0.78* / +0.76* |
| partial_in_det | ppo_res_e10 | +0.02 / -0.04 / +0.03 |
| partial_in_det | ppo_res_lstm | +0.10* / +0.02 / +0.01 |
| partial_in_det | ppo_ressched_e10 | +0.16* / +0.04 / -0.02 |
| partial_rs_det | ppo_res_e10 | -0.01 / -0.01 / -0.08* |
| partial_rs_det | ppo_res_lstm | +0.13* / +0.00 / +0.01 |
| partial_rs_det | ppo_ressched_e10 | +0.11* / +0.07 / -0.05 |
| partial_in_sampled | ppo_res_e10 | +0.07 / +0.02 / +0.12* |
| partial_in_sampled | ppo_res_lstm | +0.01 / +0.08* / -0.01 |
| partial_in_sampled | ppo_ressched_e10 | +0.07 / +0.04 / +0.10 |
| partial_rs_sampled | ppo_res_e10 | +0.04 / +0.03 / +0.09* |
| partial_rs_sampled | ppo_res_lstm | +0.05 / +0.07 / +0.05 |
| partial_rs_sampled | ppo_ressched_e10 | +0.09 / -0.03 / -0.05 |
| vs_schedule_det | ppo_res_e10 | +0.01 / -0.03 / +0.02 |
| vs_schedule_det | ppo_res_lstm | +0.02 / -0.01 / +0.04 |
| vs_schedule_det | ppo_ressched_e10 | +0.06 / +0.05 / +0.03 |
| vs_schedule_sampled | ppo_res_e10 | +0.05 / -0.01 / +0.07 |
| vs_schedule_sampled | ppo_res_lstm | -0.04 / +0.05 / -0.03 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.01 / -0.03 / +0.02 |
| event_clock | ppo_res_e10 | +0.02 / +0.04 / +0.04 |
| event_clock | ppo_res_lstm | +0.15* / +0.04 / +0.03 |
| event_clock | ppo_ressched_e10 | +0.14* / -0.07 / +0.04 |
| feedback_event_det | ppo_res_e10 | +0.01 / -0.06 / +0.00 |
| feedback_event_det | ppo_res_lstm | +0.08* / -0.04 / -0.03 |
| feedback_event_det | ppo_ressched_e10 | -0.02 / +0.12* / -0.05 |
| partial_in_event_det | ppo_res_e10 | +0.01 / -0.06 / -0.00 |
| partial_in_event_det | ppo_res_lstm | +0.11* / -0.05 / -0.01 |
| partial_in_event_det | ppo_ressched_e10 | +0.05 / +0.10 / -0.04 |
| partial_rs_event_det | ppo_res_e10 | -0.01 / -0.05 / -0.00 |
| partial_rs_event_det | ppo_res_lstm | +0.10* / -0.01 / -0.04 |
| partial_rs_event_det | ppo_ressched_e10 | +0.09 / +0.05 / +0.00 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.03 | 0.83 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.02 | 0.74 |
| R4det | ppo_ressched_e10_s4_tf | 0.02 | 0.75 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.04 | 0.94 |
| R4det | ppo_ressched_e10_s5_tf | 0.02 | 0.77 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.02 | 0.71 |
| PRin | prin_ppo_res_e10_s3_tf | 0.01 | 0.44 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | 0.25 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | 0.28 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | 0.57 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.01 | 0.34 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | 0.45 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.02 | 0.37 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.02 | 0.34 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.03 | 0.38 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.01 | 0.42 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.01 | 0.37 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | 0.31 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.01 | 0.58 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | 0.36 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | 0.55 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | 0.32 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.01 | 0.48 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | 0.33 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | 0.18 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | 0.19 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | 0.14 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.01 | 0.42 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | 0.23 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | 0.14 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | 0.26 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | 0.22 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | 0.24 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.07 | 1.38 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.06 | 1.01 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.02 | 0.87 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | 0.78 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | 0.91 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.04 | 1.16 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.03 | 0.75 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.05 | 0.89 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.02 | 0.70 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.03 | 0.63 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.02 | 0.67 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.03 | 1.14 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | 0.64 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | 0.76 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | 0.38 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | 0.28 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | 0.13 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.04 | 0.85 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.02 | 0.58 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.09 | 1.21 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.01 | 0.60 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.01 | 0.83 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | 0.64 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | 0.55 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.07 | 1.11 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.01 | 0.55 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.02 | 0.72 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | 0.36 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.03 | 0.58 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | 0.51 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | 0.31 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.02 | 0.75 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | 0.31 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.01 | 0.42 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | 0.30 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.27 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.02 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.00 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.06 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.02 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -0.06 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | 0.15 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | 0.28 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.02 | 0.68 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.01 | 0.51 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.30 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.42 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.19 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.42 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.02 | 0.33 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.02 | 0.39 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.03 | 0.41 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.19 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.01 | 0.32 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.15 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.01 | 0.37 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.22 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 0.25 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.24 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.01 | 0.31 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.62* |
| schedule_tuned | - | -0.31* |
| schedule_replay | ppo_res_e10 | +0.10 / -0.07 / -0.27* |
| schedule_replay | ppo_res_lstm | -0.16 / -0.39* / -0.16 |
| schedule_replay | ppo_ressched_e10 | -0.25 / -0.18 / -0.16 |
| discovery | ppo_res_e10 | +0.42* / +0.25* / +0.04 |
| discovery | ppo_res_lstm | +0.16* / -0.07 / +0.16* |
| discovery | ppo_ressched_e10 | +0.07 / +0.14 / +0.15 |
| feedback_det | ppo_res_e10 | +0.07 / +0.80* / +0.36* |
| feedback_det | ppo_res_lstm | +0.45* / +0.63* / +0.31* |
| feedback_det | ppo_ressched_e10 | +0.50* / +0.36* / +0.36 |
| feedback_sampled | ppo_res_e10 | +1.19* / +1.06* / +0.71* |
| feedback_sampled | ppo_res_lstm | +0.45* / +0.41* / +0.37* |
| feedback_sampled | ppo_ressched_e10 | +0.49* / +0.70* / +0.40* |
| noise | ppo_res_e10 | -0.49* / -0.19 / -0.15* |
| noise | ppo_res_lstm | -0.08 / +0.18* / -0.19* |
| noise | ppo_ressched_e10 | -0.07 / -0.16 / -0.10 |
| policy_mean | ppo_res_e10 | -0.30* / -0.59* / -0.57* |
| policy_mean | ppo_res_lstm | -0.24* / -0.52* / -0.55* |
| policy_mean | ppo_ressched_e10 | -0.63* / -0.42* / -0.29* |
| beyond_mean | ppo_res_e10 | +0.48* / +1.33* / +0.66* |
| beyond_mean | ppo_res_lstm | +0.54* / +0.76* / +0.70* |
| beyond_mean | ppo_ressched_e10 | +0.89* / +0.60* / +0.49* |
| vs_bar_det | ppo_res_e10 | +0.49* / +1.05* / +0.40* |
| vs_bar_det | ppo_res_lstm | +0.61* / +0.56* / +0.47* |
| vs_bar_det | ppo_ressched_e10 | +0.57* / +0.49* / +0.51* |
| vs_bar_sampled | ppo_res_e10 | +1.12* / +1.12* / +0.60* |
| vs_bar_sampled | ppo_res_lstm | +0.54* / +0.52* / +0.33* |
| vs_bar_sampled | ppo_ressched_e10 | +0.48* / +0.68* / +0.45* |
| vs_best10_det | ppo_res_e10 | +0.20 / +0.76* / +0.11 |
| vs_best10_det | ppo_res_lstm | +0.32* / +0.27* / +0.18 |
| vs_best10_det | ppo_ressched_e10 | +0.28 / +0.20 / +0.22 |
| total_det | ppo_res_e10 | +0.79* / +1.35* / +0.70* |
| total_det | ppo_res_lstm | +0.91* / +0.86* / +0.77* |
| total_det | ppo_ressched_e10 | +0.87* / +0.80* / +0.82* |
| partial_in_det | ppo_res_e10 | +0.31* / +1.05* / +0.38* |
| partial_in_det | ppo_res_lstm | +0.30* / +0.48* / +0.27* |
| partial_in_det | ppo_ressched_e10 | +0.46* / +0.42* / +0.39* |
| partial_rs_det | ppo_res_e10 | -0.63* / +0.29 / -0.21 |
| partial_rs_det | ppo_res_lstm | +0.09 / -0.09 / -0.43* |
| partial_rs_det | ppo_ressched_e10 | +0.09 / -0.14 / +0.07 |
| partial_in_sampled | ppo_res_e10 | +1.19* / +1.18* / +0.72* |
| partial_in_sampled | ppo_res_lstm | +0.38* / +0.54* / +0.45* |
| partial_in_sampled | ppo_ressched_e10 | +0.48* / +0.72* / +0.46* |
| partial_rs_sampled | ppo_res_e10 | +0.79* / +0.17 / +0.25 |
| partial_rs_sampled | ppo_res_lstm | -0.03 / +0.13* / +0.04 |
| partial_rs_sampled | ppo_ressched_e10 | -0.37 / +0.39* / -0.01 |
| vs_schedule_det | ppo_res_e10 | +0.49* / +1.05* / +0.40* |
| vs_schedule_det | ppo_res_lstm | +0.61* / +0.56* / +0.47* |
| vs_schedule_det | ppo_ressched_e10 | +0.57* / +0.49* / +0.51* |
| vs_schedule_sampled | ppo_res_e10 | +1.12* / +1.12* / +0.60* |
| vs_schedule_sampled | ppo_res_lstm | +0.54* / +0.52* / +0.33* |
| vs_schedule_sampled | ppo_ressched_e10 | +0.48* / +0.68* / +0.45* |
| event_clock | ppo_res_e10 | -0.35* / -0.15 / +0.28* |
| event_clock | ppo_res_lstm | +0.10* / +0.13* / +0.34* |
| event_clock | ppo_ressched_e10 | -0.01 / +0.03 / -0.11 |
| feedback_event_det | ppo_res_e10 | +0.42* / +0.95* / +0.08 |
| feedback_event_det | ppo_res_lstm | +0.35* / +0.50* / -0.03 |
| feedback_event_det | ppo_ressched_e10 | +0.52* / +0.33* / +0.47* |
| partial_in_event_det | ppo_res_e10 | +0.32* / +0.94* / +0.35* |
| partial_in_event_det | ppo_res_lstm | +0.29* / +0.46* / +0.18* |
| partial_in_event_det | ppo_ressched_e10 | +0.51* / +0.28* / +0.44* |
| partial_rs_event_det | ppo_res_e10 | +0.12 / +0.64* / -0.48* |
| partial_rs_event_det | ppo_res_lstm | +0.22* / +0.06 / +0.35* |
| partial_rs_event_det | ppo_ressched_e10 | +0.55* / +0.63* / -0.07 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.83 | 6.64 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.83 | 6.64 |
| R4det | ppo_ressched_e10_s4_tf | 0.79 | 6.48 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.81 | 6.55 |
| R4det | ppo_ressched_e10_s5_tf | 0.84 | 6.80 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.81 | 6.48 |
| PRin | prin_ppo_res_e10_s3_tf | 0.83 | 6.85 |
| PRin | prin_ppo_res_e10_s4_tf | 0.85 | 6.95 |
| PRin | prin_ppo_res_e10_s5_tf | 0.88 | 7.05 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.82 | 6.64 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.79 | 6.34 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.81 | 6.78 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.80 | 6.49 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.80 | 6.41 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.83 | 6.73 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.85 | 6.88 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.83 | 6.72 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.85 | 6.96 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.82 | 6.56 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.79 | 6.41 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.85 | 6.84 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.79 | 6.34 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.81 | 6.60 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.83 | 6.65 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.86 | 6.95 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.87 | 7.10 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.88 | 7.19 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.80 | 6.48 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.81 | 6.64 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.78 | 6.31 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.77 | 6.23 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.79 | 6.46 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.81 | 6.71 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.88 | 7.05 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.85 | 6.89 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.87 | 7.03 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.82 | 6.56 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.82 | 6.65 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.83 | 6.67 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.75 | 6.10 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.83 | 6.73 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.84 | 6.73 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.84 | 6.88 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.88 | 7.13 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.87 | 7.04 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.79 | 6.54 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.80 | 6.41 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.81 | 6.49 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.82 | 6.72 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.80 | 6.48 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.85 | 6.81 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.81 | 6.62 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.84 | 6.73 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.84 | 6.87 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.77 | 6.55 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.74 | 6.05 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.76 | 6.08 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.83 | 6.72 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.82 | 6.85 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.80 | 6.54 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.84 | 6.80 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.85 | 6.88 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.85 | 6.96 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.81 | 6.63 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.81 | 6.56 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.82 | 6.57 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.83 | 6.71 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.79 | 6.40 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.86 | 6.89 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.88 | 7.19 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.86 | 6.93 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.83 | 6.80 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.83 | 6.65 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.80 | 6.41 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.82 | 6.56 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.77 | 6.32 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.77 | 6.33 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.79 | 6.32 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.88 | 7.05 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.84 | 6.95 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.86 | 7.06 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.84 | 6.73 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.82 | 6.72 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.86 | 6.96 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.79 | 6.34 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.83 | 6.73 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.82 | 6.57 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.78 | 6.31 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.81 | 6.48 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.88 | 7.19 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.77 | 6.31 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.81 | 6.47 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.76 | 6.07 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.82 | 6.64 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.76 | 6.25 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.80 | 6.84 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.25* |
| schedule_tuned | - | +0.24 |
| schedule_replay | ppo_res_e10 | +1.12* / +1.02* / +1.13* |
| schedule_replay | ppo_res_lstm | +0.79* / +0.79* / +1.02* |
| schedule_replay | ppo_ressched_e10 | +0.41 / +0.80* / +0.64* |
| discovery | ppo_res_e10 | +0.88* / +0.78* / +0.89* |
| discovery | ppo_res_lstm | +0.55 / +0.55 / +0.78* |
| discovery | ppo_ressched_e10 | +0.17 / +0.56* / +0.40 |
| feedback_det | ppo_res_e10 | -0.01 / +0.10 / +0.07 |
| feedback_det | ppo_res_lstm | -0.28 / -0.31 / -0.36 |
| feedback_det | ppo_ressched_e10 | +0.30 / -0.25 / +0.23 |
| feedback_sampled | ppo_res_e10 | +0.97* / +0.56* / -0.31 |
| feedback_sampled | ppo_res_lstm | +0.33 / +0.01 / +0.64 |
| feedback_sampled | ppo_ressched_e10 | +0.01 / +0.30 / -0.36 |
| noise | ppo_res_e10 | -0.74* / -0.47 / +0.13 |
| noise | ppo_res_lstm | -0.42 / -0.25 / -0.88* |
| noise | ppo_ressched_e10 | +0.30 / -0.48 / +0.27 |
| policy_mean | ppo_res_e10 | +1.26* / +1.00* / +0.87* |
| policy_mean | ppo_res_lstm | +0.72 / +0.48 / +0.63 |
| policy_mean | ppo_ressched_e10 | +0.39 / +0.40 / +0.39 |
| beyond_mean | ppo_res_e10 | -0.16 / +0.12 / +0.33* |
| beyond_mean | ppo_res_lstm | -0.21 / +0.00 / +0.04 |
| beyond_mean | ppo_ressched_e10 | +0.33 / +0.15 / +0.49 |
| vs_bar_det | ppo_res_e10 | +0.86* / +0.88* / +0.96* |
| vs_bar_det | ppo_res_lstm | +0.27 / +0.24 / +0.42 |
| vs_bar_det | ppo_ressched_e10 | +0.47 / +0.30 / +0.63 |
| vs_bar_sampled | ppo_res_e10 | +1.11* / +0.87* / +0.71* |
| vs_bar_sampled | ppo_res_lstm | +0.46 / +0.31 / +0.54 |
| vs_bar_sampled | ppo_ressched_e10 | +0.47 / +0.38 / +0.31 |
| vs_best10_det | ppo_res_e10 | +0.32 / +0.34 / +0.42 |
| vs_best10_det | ppo_res_lstm | -0.27 / -0.30 / -0.12 |
| vs_best10_det | ppo_ressched_e10 | -0.07 / -0.24 / +0.09 |
| total_det | ppo_res_e10 | +2.35* / +2.36* / +2.45* |
| total_det | ppo_res_lstm | +1.76* / +1.73* / +1.91* |
| total_det | ppo_ressched_e10 | +1.96* / +1.79* / +2.12* |
| partial_in_det | ppo_res_e10 | +0.18 / +0.10 / +0.08 |
| partial_in_det | ppo_res_lstm | -0.19 / +0.07 / -0.18 |
| partial_in_det | ppo_ressched_e10 | +0.16 / +0.07 / +0.07 |
| partial_rs_det | ppo_res_e10 | -0.01 / +0.16 / +0.10 |
| partial_rs_det | ppo_res_lstm | -0.12 / -0.24 / -0.08 |
| partial_rs_det | ppo_ressched_e10 | +0.54 / -0.26 / +0.07 |
| partial_in_sampled | ppo_res_e10 | +0.33 / -0.05 / -0.31* |
| partial_in_sampled | ppo_res_lstm | +0.15 / -0.16 / +0.40 |
| partial_in_sampled | ppo_ressched_e10 | +0.41 / +0.10 / -0.22 |
| partial_rs_sampled | ppo_res_e10 | +0.67* / +0.32 / +0.01 |
| partial_rs_sampled | ppo_res_lstm | +0.08 / +0.43 / +0.63 |
| partial_rs_sampled | ppo_ressched_e10 | -0.07 / -0.30 / -0.06 |
| vs_schedule_det | ppo_res_e10 | +0.86* / +0.88* / +0.96* |
| vs_schedule_det | ppo_res_lstm | +0.27 / +0.24 / +0.42 |
| vs_schedule_det | ppo_ressched_e10 | +0.47 / +0.30 / +0.63 |
| vs_schedule_sampled | ppo_res_e10 | +1.11* / +0.87* / +0.71* |
| vs_schedule_sampled | ppo_res_lstm | +0.46 / +0.31 / +0.54 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.47 / +0.38 / +0.31 |
| event_clock | ppo_res_e10 | -0.25 / -0.07 / -0.10 |
| event_clock | ppo_res_lstm | -0.10 / -0.16 / -0.38 |
| event_clock | ppo_ressched_e10 | +0.37 / -0.33 / +0.32 |
| feedback_event_det | ppo_res_e10 | +0.24 / +0.17 / +0.17 |
| feedback_event_det | ppo_res_lstm | -0.19 / -0.15 / +0.02 |
| feedback_event_det | ppo_ressched_e10 | -0.07 / +0.07 / -0.08 |
| partial_in_event_det | ppo_res_e10 | +0.16 / +0.33 / +0.17 |
| partial_in_event_det | ppo_res_lstm | -0.12 / -0.00 / -0.25 |
| partial_in_event_det | ppo_ressched_e10 | +0.30 / -0.12 / +0.15 |
| partial_rs_event_det | ppo_res_e10 | +0.16 / -0.08 / +0.09 |
| partial_rs_event_det | ppo_res_lstm | -0.10 / -0.00 / +0.10 |
| partial_rs_event_det | ppo_ressched_e10 | -0.08 / -0.00 / -0.00 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.25 | 2.70 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.28 | 2.82 |
| R4det | ppo_ressched_e10_s4_tf | 0.18 | 3.06 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.18 | 3.23 |
| R4det | ppo_ressched_e10_s5_tf | 0.16 | 3.29 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.18 | 3.04 |
| PRin | prin_ppo_res_e10_s3_tf | 0.35 | 2.82 |
| PRin | prin_ppo_res_e10_s4_tf | 0.30 | 3.09 |
| PRin | prin_ppo_res_e10_s5_tf | 0.36 | 2.89 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.35 | 3.17 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.31 | 2.84 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.29 | 2.60 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.05 | 2.87 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.28 | 3.56 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.07 | 3.28 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.38 | 3.03 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.32 | 3.41 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.34 | 2.71 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.38 | 3.23 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.35 | 2.96 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.22 | 1.91 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.09 | 2.75 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.20 | 3.22 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.05 | 3.17 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.34 | 2.99 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.24 | 2.88 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.37 | 3.13 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.29 | 2.63 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.23 | 2.53 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.26 | 2.45 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.17 | 2.72 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.21 | 3.37 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.19 | 3.32 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.35 | 3.06 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.18 | 3.12 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.36 | 2.95 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.33 | 2.82 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.27 | 2.65 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.24 | 2.22 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.28 | 3.13 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.15 | 3.38 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.17 | 3.35 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.36 | 3.06 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.15 | 2.52 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.39 | 3.10 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.33 | 2.73 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.33 | 2.86 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.21 | 2.01 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.24 | 2.79 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.20 | 3.40 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.19 | 3.32 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.39 | 3.32 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.24 | 2.93 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.32 | 2.58 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.38 | 3.36 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.29 | 3.41 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.24 | 2.48 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.28 | 2.79 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.16 | 3.46 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.22 | 3.40 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.37 | 3.00 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.26 | 3.02 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.38 | 3.10 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.29 | 2.66 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.30 | 2.78 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.27 | 2.30 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.10 | 2.88 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.20 | 3.60 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.08 | 3.38 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.39 | 3.10 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.40 | 3.44 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.32 | 2.55 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.37 | 3.00 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.38 | 3.01 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.25 | 1.96 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.29 | 3.29 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.27 | 3.60 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.10 | 3.06 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.36 | 2.93 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.27 | 3.26 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.36 | 2.88 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.31 | 2.86 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.32 | 2.78 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.25 | 2.05 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.06 | 2.80 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.28 | 3.71 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.11 | 3.24 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.30 | 3.00 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.31 | 2.95 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.30 | 2.39 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.37 | 3.44 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.25 | 2.49 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.25 | 2.56 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.17 | 2.97 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.20 | 3.42 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.20 | 3.34 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.20* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | -0.30 / +0.02 / -0.36 |
| schedule_replay | ppo_res_lstm | -0.38 / -0.46 / -1.19* |
| schedule_replay | ppo_ressched_e10 | -0.44 / +0.47 / +0.00 |
| discovery | ppo_res_e10 | -0.30 / +0.02 / -0.36 |
| discovery | ppo_res_lstm | -0.38 / -0.46 / -1.19* |
| discovery | ppo_ressched_e10 | -0.44 / +0.47 / +0.00 |
| feedback_det | ppo_res_e10 | +0.03 / -0.01 / -0.24 |
| feedback_det | ppo_res_lstm | -0.10 / -0.11 / +0.43 |
| feedback_det | ppo_ressched_e10 | -0.09 / -0.64* / +0.05 |
| feedback_sampled | ppo_res_e10 | -0.75* / +0.10 / +0.32 |
| feedback_sampled | ppo_res_lstm | -0.55 / +0.59 / +0.38 |
| feedback_sampled | ppo_ressched_e10 | -0.15 / -0.19 / -0.31 |
| noise | ppo_res_e10 | +0.07 / -0.31 / -0.49 |
| noise | ppo_res_lstm | +0.58 / -0.29 / +0.51 |
| noise | ppo_ressched_e10 | +0.17 / -0.28 / +0.11 |
| policy_mean | ppo_res_e10 | -0.14 / +0.20 / -0.69 |
| policy_mean | ppo_res_lstm | -0.24 / -0.23 / -1.28* |
| policy_mean | ppo_ressched_e10 | +0.05 / +0.36 / -0.17 |
| beyond_mean | ppo_res_e10 | -0.14 / -0.19 / +0.08 |
| beyond_mean | ppo_res_lstm | -0.25 / -0.35 / +0.53 |
| beyond_mean | ppo_ressched_e10 | -0.59 / -0.53 / +0.23 |
| vs_bar_det | ppo_res_e10 | -0.27 / +0.01 / -0.60 |
| vs_bar_det | ppo_res_lstm | -0.49 / -0.57* / -0.75 |
| vs_bar_det | ppo_ressched_e10 | -0.53 / -0.17 / +0.06 |
| vs_bar_sampled | ppo_res_e10 | -0.99* / -0.19 / -0.53 |
| vs_bar_sampled | ppo_res_lstm | -0.35 / -0.16 / -0.29 |
| vs_bar_sampled | ppo_ressched_e10 | -0.42 / -0.01 / -0.20 |
| vs_best10_det | ppo_res_e10 | -0.66 / -0.37 / -0.98* |
| vs_best10_det | ppo_res_lstm | -0.87* / -0.95* / -1.13* |
| vs_best10_det | ppo_ressched_e10 | -0.91* / -0.55 / -0.33 |
| total_det | ppo_res_e10 | +1.92* / +2.21* / +1.59* |
| total_det | ppo_res_lstm | +1.71* / +1.62* / +1.44* |
| total_det | ppo_ressched_e10 | +1.66* / +2.02* / +2.25* |
| partial_in_det | ppo_res_e10 | +0.14 / +0.16 / -0.26 |
| partial_in_det | ppo_res_lstm | -0.42 / -0.17 / -0.11 |
| partial_in_det | ppo_ressched_e10 | -0.16 / -0.49 / +0.01 |
| partial_rs_det | ppo_res_e10 | -0.10 / +0.13 / -0.32 |
| partial_rs_det | ppo_res_lstm | -0.07 / +0.01 / +0.26 |
| partial_rs_det | ppo_ressched_e10 | -0.42 / -0.31 / -0.05 |
| partial_in_sampled | ppo_res_e10 | -0.74 / +0.17 / -0.42 |
| partial_in_sampled | ppo_res_lstm | +0.25 / +0.55 / +0.49 |
| partial_in_sampled | ppo_ressched_e10 | +0.10 / -0.14 / -0.29 |
| partial_rs_sampled | ppo_res_e10 | -1.07* / +0.12 / +0.13 |
| partial_rs_sampled | ppo_res_lstm | -0.48 / -0.33 / +0.46 |
| partial_rs_sampled | ppo_ressched_e10 | +0.03 / -0.23 / -0.36 |
| vs_schedule_det | ppo_res_e10 | -0.27 / +0.01 / -0.60 |
| vs_schedule_det | ppo_res_lstm | -0.49 / -0.57* / -0.75 |
| vs_schedule_det | ppo_ressched_e10 | -0.53 / -0.17 / +0.06 |
| vs_schedule_sampled | ppo_res_e10 | -0.99* / -0.19 / -0.53 |
| vs_schedule_sampled | ppo_res_lstm | -0.35 / -0.16 / -0.29 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.42 / -0.01 / -0.20 |
| event_clock | ppo_res_e10 | +0.07 / -0.24 / +0.22 |
| event_clock | ppo_res_lstm | -0.20 / +0.00 / +0.25 |
| event_clock | ppo_ressched_e10 | +0.08 / -0.10 / +0.14 |
| feedback_event_det | ppo_res_e10 | -0.04 / +0.22 / -0.46 |
| feedback_event_det | ppo_res_lstm | +0.09 / -0.12 / +0.19 |
| feedback_event_det | ppo_ressched_e10 | -0.18 / -0.54 / -0.09 |
| partial_in_event_det | ppo_res_e10 | -0.07 / -0.16 / -0.07 |
| partial_in_event_det | ppo_res_lstm | -0.48 / -0.29 / +0.57* |
| partial_in_event_det | ppo_ressched_e10 | -0.05 / -0.15 / +0.12 |
| partial_rs_event_det | ppo_res_e10 | -0.10 / +0.73* / -0.47 |
| partial_rs_event_det | ppo_res_lstm | +0.02 / -0.20 / +0.48 |
| partial_rs_event_det | ppo_ressched_e10 | -0.09 / -0.33 / -0.03 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.12 | 3.24 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.07 | 3.03 |
| R4det | ppo_ressched_e10_s4_tf | 0.16 | 4.07 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.10 | 4.13 |
| R4det | ppo_ressched_e10_s5_tf | 0.12 | 3.29 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.12 | 3.59 |
| PRin | prin_ppo_res_e10_s3_tf | 0.04 | 2.62 |
| PRin | prin_ppo_res_e10_s4_tf | 0.01 | 2.81 |
| PRin | prin_ppo_res_e10_s5_tf | 0.04 | 2.61 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.10 | 2.97 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.06 | 2.72 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.05 | 2.29 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.09 | 3.05 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.06 | 2.85 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.07 | 2.91 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.11 | 2.99 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.08 | 3.24 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.12 | 3.36 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.30 | 4.76 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.33 | 4.80 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.19 | 4.49 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.06 | 3.49 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.10 | 4.01 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.16 | 3.74 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.04 | 2.68 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.01 | 2.96 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.04 | 3.00 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.09 | 3.19 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.17 | 3.35 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.05 | 3.11 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.09 | 2.69 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.05 | 2.77 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.03 | 3.01 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.13 | 3.03 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.11 | 3.05 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.11 | 3.00 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.31 | 4.66 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.35 | 4.56 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.15 | 4.23 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.11 | 3.16 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.08 | 2.94 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.13 | 3.27 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.05 | 2.70 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.10 | 3.14 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.09 | 3.08 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.26 | 4.51 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.37 | 4.83 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.20 | 4.35 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.10 | 3.34 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.10 | 3.57 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.15 | 3.48 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.11 | 3.00 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.07 | 3.12 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.06 | 3.00 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.32 | 4.63 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.31 | 4.61 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.15 | 4.15 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.04 | 2.73 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.08 | 2.96 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.13 | 3.29 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.11 | 2.98 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.06 | 3.20 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.08 | 3.03 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.31 | 4.82 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.35 | 5.03 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.26 | 4.63 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.04 | 3.44 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.15 | 4.25 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.21 | 4.10 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.05 | 2.45 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 2.73 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 2.41 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.08 | 2.68 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.05 | 2.52 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.01 | 2.74 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.06 | 2.43 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.02 | 2.40 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.05 | 2.58 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.10 | 2.86 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.01 | 2.90 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.02 | 2.92 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.21 | 3.50 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.10 | 3.01 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.05 | 2.51 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.11 | 2.98 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.09 | 2.96 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.07 | 2.93 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.05 | 2.52 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.02 | 2.72 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.04 | 3.01 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.12 | 3.46 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.09 | 2.91 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.09 | 3.45 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.06 | 2.62 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.04 | 2.87 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.08 | 3.07 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.87* |
| schedule_tuned | - | +0.09 |
| schedule_replay | ppo_res_e10 | +0.45* / +0.49* / +0.51* |
| schedule_replay | ppo_res_lstm | +1.09* / +0.60* / +0.10 |
| schedule_replay | ppo_ressched_e10 | +0.57* / +0.55* / +0.52* |
| discovery | ppo_res_e10 | +0.35 / +0.40 / +0.42* |
| discovery | ppo_res_lstm | +0.99* / +0.51* / +0.01 |
| discovery | ppo_ressched_e10 | +0.48* / +0.45 / +0.43 |
| feedback_det | ppo_res_e10 | +0.14 / +0.57 / +0.01 |
| feedback_det | ppo_res_lstm | +1.48* / +1.36* / +2.10* |
| feedback_det | ppo_ressched_e10 | +0.25 / +1.12* / +0.36 |
| feedback_sampled | ppo_res_e10 | +0.50* / +0.40* / +0.19 |
| feedback_sampled | ppo_res_lstm | +1.26* / +1.74* / +0.55* |
| feedback_sampled | ppo_ressched_e10 | +0.41 / +1.26* / +0.52* |
| noise | ppo_res_e10 | -0.34 / -0.18 / +0.08 |
| noise | ppo_res_lstm | -0.04 / -0.10 / +0.94* |
| noise | ppo_ressched_e10 | -0.37 / -0.09 / +0.14 |
| policy_mean | ppo_res_e10 | +0.04 / +0.32 / +0.01 |
| policy_mean | ppo_res_lstm | +0.27 / +0.11 / +0.33 |
| policy_mean | ppo_ressched_e10 | +0.02 / -0.01 / +0.17 |
| beyond_mean | ppo_res_e10 | +0.55* / +0.74* / +0.52* |
| beyond_mean | ppo_res_lstm | +2.30* / +1.86* / +1.87* |
| beyond_mean | ppo_ressched_e10 | +0.80* / +1.67* / +0.71* |
| vs_bar_det | ppo_res_e10 | +0.50* / +0.97* / +0.43 |
| vs_bar_det | ppo_res_lstm | +2.47* / +1.87* / +2.11* |
| vs_bar_det | ppo_ressched_e10 | +0.73* / +1.57* / +0.79* |
| vs_bar_sampled | ppo_res_e10 | +0.52* / +0.61* / +0.69* |
| vs_bar_sampled | ppo_res_lstm | +2.21* / +2.14* / +1.50* |
| vs_bar_sampled | ppo_ressched_e10 | +0.52* / +1.63* / +1.09* |
| vs_best10_det | ppo_res_e10 | -1.30* / -0.83* / -1.37* |
| vs_best10_det | ppo_res_lstm | +0.67 / +0.07 / +0.30 |
| vs_best10_det | ppo_ressched_e10 | -1.07* / -0.23 / -1.01* |
| total_det | ppo_res_e10 | +1.47* / +1.94* / +1.40* |
| total_det | ppo_res_lstm | +3.44* / +2.84* / +3.07* |
| total_det | ppo_ressched_e10 | +1.70* / +2.54* / +1.76* |
| partial_in_det | ppo_res_e10 | +0.39 / +0.66* / +0.33 |
| partial_in_det | ppo_res_lstm | +2.01* / +1.65* / +2.32* |
| partial_in_det | ppo_ressched_e10 | +0.19 / +1.23* / +0.39 |
| partial_rs_det | ppo_res_e10 | -0.03 / +0.42 / -0.07 |
| partial_rs_det | ppo_res_lstm | +0.32 / -0.18 / +0.38 |
| partial_rs_det | ppo_ressched_e10 | +0.08 / +1.13* / +0.02 |
| partial_in_sampled | ppo_res_e10 | +0.34 / +0.16 / +0.20 |
| partial_in_sampled | ppo_res_lstm | +1.53* / +1.30* / +0.90* |
| partial_in_sampled | ppo_ressched_e10 | +0.33 / +1.36* / +0.58* |
| partial_rs_sampled | ppo_res_e10 | +0.02 / +0.00 / +0.20 |
| partial_rs_sampled | ppo_res_lstm | +0.09 / +0.03 / -0.15 |
| partial_rs_sampled | ppo_ressched_e10 | +0.29 / +1.17* / +0.30 |
| vs_schedule_det | ppo_res_e10 | +0.50 / +0.97* / +0.43 |
| vs_schedule_det | ppo_res_lstm | +2.47* / +1.87* / +2.11* |
| vs_schedule_det | ppo_ressched_e10 | +0.73* / +1.57* / +0.79* |
| vs_schedule_sampled | ppo_res_e10 | +0.52* / +0.61* / +0.69* |
| vs_schedule_sampled | ppo_res_lstm | +2.21* / +2.14* / +1.50* |
| vs_schedule_sampled | ppo_ressched_e10 | +0.52* / +1.63* / +1.09* |
| event_clock | ppo_res_e10 | +0.12 / +0.30 / +0.10 |
| event_clock | ppo_res_lstm | +1.33* / +2.02* / +2.12* |
| event_clock | ppo_ressched_e10 | +0.45 / +1.29* / +1.17* |
| feedback_event_det | ppo_res_e10 | +0.03 / +0.27 / -0.09 |
| feedback_event_det | ppo_res_lstm | +0.15 / -0.66* / -0.02 |
| feedback_event_det | ppo_ressched_e10 | -0.20 / -0.18 / -0.81* |
| partial_in_event_det | ppo_res_e10 | +0.01 / +0.23 / -0.42 |
| partial_in_event_det | ppo_res_lstm | +0.21 / -0.42 / +0.12 |
| partial_in_event_det | ppo_ressched_e10 | -0.25 / +0.06 / -0.45 |
| partial_rs_event_det | ppo_res_e10 | +0.31 / +0.33 / -0.14 |
| partial_rs_event_det | ppo_res_lstm | +0.46 / -0.46 / +0.26 |
| partial_rs_event_det | ppo_ressched_e10 | -0.10 / +0.50 / -0.19 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | -0.83 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | -0.83 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | -0.88 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | -0.88 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | -0.93 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | -0.92 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | -0.96 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | -0.95 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | -0.97 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | -0.97 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | -0.99 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | -0.93 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | -0.87 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | -0.92 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | -0.86 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | -0.95 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | -0.94 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | -0.93 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | -0.96 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | -0.95 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | -0.92 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | -0.85 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | -0.93 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | -0.88 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -0.96 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -0.98 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | -0.94 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | -0.95 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -0.95 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | -0.90 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | -0.91 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | -0.89 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | -0.91 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | -0.94 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | -0.91 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | -0.96 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | -0.95 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | -0.93 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | -0.89 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | -0.98 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | -0.88 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | -0.90 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | -0.96 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | -0.96 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | -0.90 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | -0.97 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | -0.95 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | -0.89 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | -0.95 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | -0.89 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | -0.94 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | -0.97 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | -0.97 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | -1.01 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | -0.95 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | -0.94 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | -0.91 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | -0.85 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | -0.93 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | -0.96 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | -0.95 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | -0.95 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | -0.92 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | -0.94 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | -0.93 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | -0.92 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | -0.89 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.94 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.97 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.98 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -1.00 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -0.96 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -0.95 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.99 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.98 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.94 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.98 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.95 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | -0.96 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | -0.98 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | -0.97 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.97 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.94 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.95 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.93 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | -0.92 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | -0.96 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | -0.94 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.39* |
| schedule_tuned | - | -0.04 |
| schedule_replay | ppo_res_e10 | -0.04 / -0.06 / -0.04 |
| schedule_replay | ppo_res_lstm | -0.01 / -0.05 / -0.02 |
| schedule_replay | ppo_ressched_e10 | -0.03 / -0.05 / -0.03 |
| discovery | ppo_res_e10 | +0.01 / -0.01 / -0.00 |
| discovery | ppo_res_lstm | +0.04 / -0.01 / +0.03 |
| discovery | ppo_ressched_e10 | +0.02 / -0.01 / +0.01 |
| feedback_det | ppo_res_e10 | +0.05 / +0.05 / +0.05 |
| feedback_det | ppo_res_lstm | +0.03 / +0.05 / +0.04 |
| feedback_det | ppo_ressched_e10 | +0.13* / +0.11* / +0.04 |
| feedback_sampled | ppo_res_e10 | +0.02 / +0.01 / +0.02 |
| feedback_sampled | ppo_res_lstm | +0.04 / +0.10* / -0.02 |
| feedback_sampled | ppo_ressched_e10 | +0.08 / +0.08 / +0.02 |
| noise | ppo_res_e10 | -0.02 / +0.02 / +0.04 |
| noise | ppo_res_lstm | -0.01 / -0.01 / +0.02 |
| noise | ppo_ressched_e10 | +0.04 / +0.02 / +0.03 |
| policy_mean | ppo_res_e10 | -0.01 / -0.04 / -0.04 |
| policy_mean | ppo_res_lstm | -0.03 / -0.04 / -0.05 |
| policy_mean | ppo_ressched_e10 | -0.07 / -0.03 / -0.02 |
| beyond_mean | ppo_res_e10 | +0.03 / +0.04 / +0.04 |
| beyond_mean | ppo_res_lstm | +0.05 / +0.04 / +0.07* |
| beyond_mean | ppo_ressched_e10 | +0.17* / +0.09 / +0.02 |
| vs_bar_det | ppo_res_e10 | +0.06 / +0.04 / +0.05 |
| vs_bar_det | ppo_res_lstm | +0.06 / +0.04 / +0.07 |
| vs_bar_det | ppo_ressched_e10 | +0.14* / +0.10 / +0.05 |
| vs_bar_sampled | ppo_res_e10 | +0.01 / +0.02 / +0.06 |
| vs_bar_sampled | ppo_res_lstm | +0.06 / +0.08 / +0.03 |
| vs_bar_sampled | ppo_ressched_e10 | +0.14* / +0.09 / +0.06 |
| vs_best10_det | ppo_res_e10 | -0.00 / -0.02 / -0.02 |
| vs_best10_det | ppo_res_lstm | -0.00 / -0.02 / +0.01 |
| vs_best10_det | ppo_ressched_e10 | +0.08 / +0.04 / -0.02 |
| total_det | ppo_res_e10 | +0.40* / +0.39* / +0.39* |
| total_det | ppo_res_lstm | +0.41* / +0.39* / +0.41* |
| total_det | ppo_ressched_e10 | +0.49* / +0.45* / +0.39* |
| partial_in_det | ppo_res_e10 | +0.05 / +0.01 / +0.04 |
| partial_in_det | ppo_res_lstm | +0.05* / +0.05 / +0.03 |
| partial_in_det | ppo_ressched_e10 | +0.04 / +0.04 / -0.07 |
| partial_rs_det | ppo_res_e10 | -0.01 / +0.00 / -0.02 |
| partial_rs_det | ppo_res_lstm | +0.05 / +0.02 / +0.02 |
| partial_rs_det | ppo_ressched_e10 | +0.05 / +0.10* / -0.05 |
| partial_in_sampled | ppo_res_e10 | +0.01 / +0.00 / +0.06* |
| partial_in_sampled | ppo_res_lstm | +0.03 / +0.06* / +0.01 |
| partial_in_sampled | ppo_ressched_e10 | +0.07 / +0.03 / -0.03 |
| partial_rs_sampled | ppo_res_e10 | +0.01 / -0.01 / +0.05 |
| partial_rs_sampled | ppo_res_lstm | +0.05 / +0.11* / +0.00 |
| partial_rs_sampled | ppo_ressched_e10 | +0.11* / +0.03 / -0.07 |
| vs_schedule_det | ppo_res_e10 | +0.06 / +0.04 / +0.05 |
| vs_schedule_det | ppo_res_lstm | +0.06 / +0.04 / +0.07 |
| vs_schedule_det | ppo_ressched_e10 | +0.14* / +0.10 / +0.05 |
| vs_schedule_sampled | ppo_res_e10 | +0.01 / +0.02 / +0.06 |
| vs_schedule_sampled | ppo_res_lstm | +0.06 / +0.08 / +0.03 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.14* / +0.09 / +0.06 |
| event_clock | ppo_res_e10 | +0.03 / +0.03 / +0.03 |
| event_clock | ppo_res_lstm | -0.01 / +0.06 / +0.01 |
| event_clock | ppo_ressched_e10 | +0.03 / +0.07 / +0.07 |
| feedback_event_det | ppo_res_e10 | +0.02 / +0.02 / +0.02 |
| feedback_event_det | ppo_res_lstm | +0.03 / -0.02 / +0.03 |
| feedback_event_det | ppo_ressched_e10 | +0.09* / +0.04 / -0.04 |
| partial_in_event_det | ppo_res_e10 | +0.03 / -0.00 / -0.00 |
| partial_in_event_det | ppo_res_lstm | +0.05 / +0.02 / +0.02 |
| partial_in_event_det | ppo_ressched_e10 | +0.01 / +0.05 / -0.05 |
| partial_rs_event_det | ppo_res_e10 | -0.02 / +0.02 / +0.03 |
| partial_rs_event_det | ppo_res_lstm | -0.01 / +0.03 / +0.04 |
| partial_rs_event_det | ppo_ressched_e10 | +0.05 / +0.08 / -0.04 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 1.13 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 0.83 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 0.82 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 0.66 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 1.26 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 1.00 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | 0.61 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | 0.57 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | -0.20 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | 0.01 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | 0.46 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | 0.31 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | 0.92 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | 1.09 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | 1.05 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | 0.12 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | 1.10 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | -0.24 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | 0.68 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | 0.95 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | 0.53 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | 0.80 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | 0.93 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | 0.82 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | 0.45 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -0.18 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -0.01 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | 0.02 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | 0.43 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -0.16 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | 1.00 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | 0.87 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | 1.57 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | 0.45 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | 0.02 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | -0.25 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | 0.39 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | 0.65 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | 0.19 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | 1.07 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | 1.28 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | 0.80 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | 0.44 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | 0.18 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | -0.27 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | 0.68 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | 1.09 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | 0.61 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | 0.99 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | 0.50 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | 1.20 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | 0.01 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | -0.03 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | -0.31 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | -0.26 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | 0.71 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | -0.31 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | 1.45 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | 0.98 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | 0.22 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | 0.21 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | 0.90 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | -0.19 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | 0.77 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | 0.59 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | 0.68 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | 0.78 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | 0.95 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | 0.79 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.07 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.41 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.52 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.75 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.79 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.93 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -0.59 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -0.21 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -0.91 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.83 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.26 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.22 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.30 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.39 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.40 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | 1.06 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 1.07 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 1.31 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.10 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.09 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.30 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.26 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.17 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.27 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 0.89 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.71 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 0.24 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.92* |
| schedule_tuned | - | +1.32* |
| schedule_replay | ppo_res_e10 | +1.27* / +0.18 / +0.22* |
| schedule_replay | ppo_res_lstm | +0.15 / +0.83* / +0.84* |
| schedule_replay | ppo_ressched_e10 | +1.50* / +1.51* / +1.75* |
| discovery | ppo_res_e10 | -0.05 / -1.14* / -1.10* |
| discovery | ppo_res_lstm | -1.18* / -0.49 / -0.48 |
| discovery | ppo_ressched_e10 | +0.18 / +0.19 / +0.43 |
| feedback_det | ppo_res_e10 | -0.96* / +0.70* / +0.14 |
| feedback_det | ppo_res_lstm | +0.33 / +0.21 / -0.20 |
| feedback_det | ppo_ressched_e10 | +0.07 / -0.25 / -0.05 |
| feedback_sampled | ppo_res_e10 | +0.27 / +0.84* / +0.18 |
| feedback_sampled | ppo_res_lstm | +0.30 / +0.05 / +0.99* |
| feedback_sampled | ppo_ressched_e10 | -0.06 / -0.05 / +0.76* |
| noise | ppo_res_e10 | -0.73 / +0.17 / -0.08 |
| noise | ppo_res_lstm | +0.04 / -0.22 / -0.67* |
| noise | ppo_ressched_e10 | -0.17 / -0.36 / -1.07* |
| policy_mean | ppo_res_e10 | +0.51* / +0.03 / -0.07 |
| policy_mean | ppo_res_lstm | -0.31 / -0.35 / -0.49* |
| policy_mean | ppo_ressched_e10 | -0.15 / +0.23 / -0.47* |
| beyond_mean | ppo_res_e10 | -0.20 / +0.85* / +0.44* |
| beyond_mean | ppo_res_lstm | +0.79* / +1.39* / +1.13* |
| beyond_mean | ppo_ressched_e10 | +1.72* / +1.03* / +2.17* |
| vs_bar_det | ppo_res_e10 | -1.01* / -0.44 / -0.96* |
| vs_bar_det | ppo_res_lstm | -0.85* / -0.28 / -0.68 |
| vs_bar_det | ppo_ressched_e10 | +0.25 / -0.07 / +0.37 |
| vs_bar_sampled | ppo_res_e10 | -0.50 / -0.14 / -1.01* |
| vs_bar_sampled | ppo_res_lstm | -0.84* / -0.66 / -0.16 |
| vs_bar_sampled | ppo_ressched_e10 | -0.05 / -0.22 / +0.12 |
| vs_best10_det | ppo_res_e10 | -1.26* / -0.69 / -1.20* |
| vs_best10_det | ppo_res_lstm | -1.09* / -0.53 / -0.93* |
| vs_best10_det | ppo_ressched_e10 | +0.00 / -0.32 / +0.13 |
| total_det | ppo_res_e10 | +1.24* / +1.80* / +1.29* |
| total_det | ppo_res_lstm | +1.40* / +1.96* / +1.57* |
| total_det | ppo_ressched_e10 | +2.50* / +2.18* / +2.62* |
| partial_in_det | ppo_res_e10 | -0.73 / -0.13 / +0.13 |
| partial_in_det | ppo_res_lstm | +0.02 / +0.14 / -0.11 |
| partial_in_det | ppo_ressched_e10 | +0.21 / -0.28 / +0.21 |
| partial_rs_det | ppo_res_e10 | -0.58 / +0.42 / +0.17 |
| partial_rs_det | ppo_res_lstm | -0.35 / -0.05 / +0.01 |
| partial_rs_det | ppo_ressched_e10 | +0.06 / -0.47 / +0.46 |
| partial_in_sampled | ppo_res_e10 | -0.07 / +0.92* / -0.11 |
| partial_in_sampled | ppo_res_lstm | +0.02 / -0.20 / +0.88* |
| partial_in_sampled | ppo_ressched_e10 | -0.16 / -0.20 / -0.57 |
| partial_rs_sampled | ppo_res_e10 | +0.37 / +0.78* / +0.19 |
| partial_rs_sampled | ppo_res_lstm | +0.30 / -0.48 / +1.04* |
| partial_rs_sampled | ppo_ressched_e10 | -0.62 / -0.31 / +0.78* |
| vs_schedule_det | ppo_res_e10 | -1.01* / -0.44 / -0.96* |
| vs_schedule_det | ppo_res_lstm | -0.85* / -0.28 / -0.68 |
| vs_schedule_det | ppo_ressched_e10 | +0.25 / -0.07 / +0.37 |
| vs_schedule_sampled | ppo_res_e10 | -0.50 / -0.14 / -1.01* |
| vs_schedule_sampled | ppo_res_lstm | -0.84* / -0.66 / -0.16 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.05 / -0.22 / +0.12 |
| event_clock | ppo_res_e10 | -0.62 / +1.16* / +0.03 |
| event_clock | ppo_res_lstm | +1.06* / +0.20 / +0.28 |
| event_clock | ppo_ressched_e10 | -0.28 / -0.12 / -0.52 |
| feedback_event_det | ppo_res_e10 | -0.34 / -0.46 / +0.11 |
| feedback_event_det | ppo_res_lstm | -0.73 / +0.01 / -0.47 |
| feedback_event_det | ppo_ressched_e10 | +0.35 / -0.13 / +0.46 |
| partial_in_event_det | ppo_res_e10 | -0.24 / -0.65 / +0.16 |
| partial_in_event_det | ppo_res_lstm | -0.64* / -0.35 / -0.33 |
| partial_in_event_det | ppo_ressched_e10 | +0.34 / -0.12 / +0.43 |
| partial_rs_event_det | ppo_res_e10 | -0.57 / +0.26 / +0.19 |
| partial_rs_event_det | ppo_res_lstm | -0.65 / -0.49 / -0.40 |
| partial_rs_event_det | ppo_ressched_e10 | +0.14 / +0.31 / +0.06 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 0.26 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 0.44 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 0.27 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 0.44 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 0.52 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 0.11 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | 0.25 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | -0.07 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | -0.48 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | -0.29 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | -0.04 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | 0.09 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | -0.08 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | 0.68 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | 0.69 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | -0.12 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | 0.14 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | -0.52 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | 0.11 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | 0.40 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | 0.77 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | 0.65 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | 0.92 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | 0.53 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | -0.06 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -0.04 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -0.59 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | -0.19 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | -0.25 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -0.02 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | 0.04 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | 0.73 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | 0.38 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | 0.28 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | -0.52 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | -0.38 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | 0.04 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | 0.43 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | 0.12 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | 0.48 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | 0.65 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | 0.46 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | 0.20 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | 0.13 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | -0.40 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | 0.34 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | 0.17 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | 0.36 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | 0.47 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | 0.92 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | 0.61 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | -0.42 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | -0.40 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | -0.29 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | -0.13 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | -0.07 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | -0.02 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | 0.48 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | 0.24 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | 0.14 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | -0.05 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | 0.17 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | -0.52 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | 0.22 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | 0.51 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | 0.60 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | 0.65 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | 0.92 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | 0.75 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -0.70 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.47 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.64 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -0.81 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.37 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.89 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -0.12 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -0.64 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -1.03 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.30 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.21 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.44 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.41 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.19 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.06 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | -0.08 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 0.68 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 0.50 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.01 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.36 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.57 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.18 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.08 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.18 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | -0.02 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.69 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 0.15 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.84* |
| schedule_tuned | - | +0.95* |
| schedule_replay | ppo_res_e10 | +0.90* / +0.39 / +0.16 |
| schedule_replay | ppo_res_lstm | +0.19 / +0.41* / +0.67* |
| schedule_replay | ppo_ressched_e10 | +0.52* / +1.29* / +1.10* |
| discovery | ppo_res_e10 | -0.05 / -0.56 / -0.79* |
| discovery | ppo_res_lstm | -0.76* / -0.54* / -0.29 |
| discovery | ppo_ressched_e10 | -0.43 / +0.33 / +0.15 |
| feedback_det | ppo_res_e10 | -0.09 / +0.18 / +0.07 |
| feedback_det | ppo_res_lstm | +0.46* / +0.17 / +0.05 |
| feedback_det | ppo_ressched_e10 | +0.34 / -0.41 / +0.02 |
| feedback_sampled | ppo_res_e10 | +0.16 / +0.19 / +0.19 |
| feedback_sampled | ppo_res_lstm | -0.10 / -0.05 / +0.59* |
| feedback_sampled | ppo_ressched_e10 | +0.46 / -0.24 / -0.04 |
| noise | ppo_res_e10 | -0.31 / -0.15 / -0.13 |
| noise | ppo_res_lstm | +0.23 / +0.27 / -0.25 |
| noise | ppo_ressched_e10 | +0.06 / +0.00 / -0.35 |
| policy_mean | ppo_res_e10 | -0.10 / +0.14 / -0.04 |
| policy_mean | ppo_res_lstm | -0.21 / +0.23 / -0.29* |
| policy_mean | ppo_ressched_e10 | +0.48 / -0.03 / -0.43* |
| beyond_mean | ppo_res_e10 | +0.91* / +0.44 / +0.27 |
| beyond_mean | ppo_res_lstm | +0.86* / +0.35 / +1.01* |
| beyond_mean | ppo_ressched_e10 | +0.38 / +0.91* / +1.55* |
| vs_bar_det | ppo_res_e10 | -0.14 / -0.38 / -0.72* |
| vs_bar_det | ppo_res_lstm | -0.30 / -0.37 / -0.24 |
| vs_bar_det | ppo_ressched_e10 | -0.09 / -0.08 / +0.17 |
| vs_bar_sampled | ppo_res_e10 | -0.20 / -0.53 / -0.73* |
| vs_bar_sampled | ppo_res_lstm | -0.63* / -0.32 / +0.06 |
| vs_bar_sampled | ppo_ressched_e10 | +0.09 / +0.09 / -0.24 |
| vs_best10_det | ppo_res_e10 | +0.12 / -0.12 / -0.46 |
| vs_best10_det | ppo_res_lstm | -0.04 / -0.11 / +0.02 |
| vs_best10_det | ppo_ressched_e10 | +0.17 / +0.18 / +0.43 |
| total_det | ppo_res_e10 | +1.64* / +1.41* / +1.07* |
| total_det | ppo_res_lstm | +1.49* / +1.42* / +1.55* |
| total_det | ppo_ressched_e10 | +1.70* / +1.71* / +1.95* |
| partial_in_det | ppo_res_e10 | -0.04 / +0.04 / +0.11 |
| partial_in_det | ppo_res_lstm | +0.34 / +0.03 / +0.02 |
| partial_in_det | ppo_ressched_e10 | +0.34 / -0.41 / -0.17 |
| partial_rs_det | ppo_res_e10 | -0.07 / +0.50* / +0.01 |
| partial_rs_det | ppo_res_lstm | +0.01 / -0.44 / -0.01 |
| partial_rs_det | ppo_ressched_e10 | -0.22 / -0.38 / +0.05 |
| partial_in_sampled | ppo_res_e10 | +0.21 / -0.14 / +0.21* |
| partial_in_sampled | ppo_res_lstm | -0.09 / +0.28 / +0.43 |
| partial_in_sampled | ppo_ressched_e10 | +0.40 / -0.28 / -0.26 |
| partial_rs_sampled | ppo_res_e10 | +0.57 / +0.22 / -0.09 |
| partial_rs_sampled | ppo_res_lstm | -0.15 / +0.10 / +0.42 |
| partial_rs_sampled | ppo_ressched_e10 | -0.04 / +0.20 / -0.03 |
| vs_schedule_det | ppo_res_e10 | -0.14 / -0.38 / -0.72* |
| vs_schedule_det | ppo_res_lstm | -0.30 / -0.37 / -0.24 |
| vs_schedule_det | ppo_ressched_e10 | -0.09 / -0.08 / +0.17 |
| vs_schedule_sampled | ppo_res_e10 | -0.20 / -0.53 / -0.73* |
| vs_schedule_sampled | ppo_res_lstm | -0.63* / -0.32 / +0.06 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.09 / +0.09 / -0.24 |
| event_clock | ppo_res_e10 | -0.35 / +0.38 / -0.08 |
| event_clock | ppo_res_lstm | +0.63* / +0.70* / +0.53* |
| event_clock | ppo_ressched_e10 | +0.73* / +0.24 / +0.25 |
| feedback_event_det | ppo_res_e10 | +0.26 / -0.20 / +0.15 |
| feedback_event_det | ppo_res_lstm | -0.17 / -0.53 / -0.48* |
| feedback_event_det | ppo_ressched_e10 | -0.39 / -0.65* / -0.23 |
| partial_in_event_det | ppo_res_e10 | +0.33 / -0.17 / +0.15 |
| partial_in_event_det | ppo_res_lstm | -0.06 / -0.42 / -0.65* |
| partial_in_event_det | ppo_ressched_e10 | -0.39 / -0.65* / -0.02 |
| partial_rs_event_det | ppo_res_e10 | +0.01 / -0.16 / +0.03 |
| partial_rs_event_det | ppo_res_lstm | -0.29 / -0.18 / -0.25 |
| partial_rs_event_det | ppo_ressched_e10 | -0.21 / -0.65* / -0.10 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | -1.07 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | -0.97 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | -1.12 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | -1.01 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | -1.04 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | -1.15 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | -0.99 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | -1.15 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | -1.14 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | -1.02 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | -0.99 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | -1.02 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | -1.13 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | -1.04 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | -1.03 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | -1.05 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | -0.90 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | -1.03 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | -0.82 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | -1.09 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | -1.00 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | -0.84 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | -1.05 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | -1.23 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -1.09 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -1.22 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | -1.11 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | -1.10 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -1.22 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | -0.99 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | -1.05 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | -1.19 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | -1.04 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | -0.91 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | -1.02 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | -0.92 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | -1.00 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | -1.16 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | -0.99 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | -0.99 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | -1.00 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | -0.93 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | -1.01 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | -1.15 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | -1.05 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | -0.78 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | -1.05 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | -0.85 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | -0.91 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | -1.19 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | -0.80 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | -1.05 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | -1.05 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | -0.97 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | -1.00 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | -1.13 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | -0.97 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | -1.10 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | -1.16 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | -1.04 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | -0.86 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | -1.00 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | -1.00 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | -0.80 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | -1.13 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | -0.86 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | -0.84 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | -1.17 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -1.26 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.19 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -1.11 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -1.18 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -1.21 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -1.16 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -1.30 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -1.30 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -1.13 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -1.04 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -1.16 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -1.08 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -1.07 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.99 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | -0.95 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | -0.94 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | -1.13 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -1.11 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -1.11 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -1.21 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.96 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.96 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -1.16 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | -1.04 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | -1.11 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | -1.14 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.22* |
| schedule_tuned | - | +0.03 |
| schedule_replay | ppo_res_e10 | +0.15 / +0.08 / -0.04 |
| schedule_replay | ppo_res_lstm | +0.04 / +0.05 / +0.13 |
| schedule_replay | ppo_ressched_e10 | +0.17* / +0.18 / -0.00 |
| discovery | ppo_res_e10 | +0.12 / +0.05 / -0.07 |
| discovery | ppo_res_lstm | +0.01 / +0.02 / +0.09 |
| discovery | ppo_ressched_e10 | +0.14 / +0.15 / -0.04 |
| feedback_det | ppo_res_e10 | +0.05 / +0.02 / +0.22* |
| feedback_det | ppo_res_lstm | +0.04 / +0.08 / -0.15 |
| feedback_det | ppo_ressched_e10 | -0.12 / -0.18 / +0.08 |
| feedback_sampled | ppo_res_e10 | +0.14 / +0.13 / +0.17 |
| feedback_sampled | ppo_res_lstm | -0.07 / +0.06 / +0.05 |
| feedback_sampled | ppo_ressched_e10 | +0.07 / +0.11 / -0.00 |
| noise | ppo_res_e10 | -0.14 / -0.07 / -0.04 |
| noise | ppo_res_lstm | +0.12 / +0.11 / -0.17 |
| noise | ppo_ressched_e10 | -0.09 / -0.17 / -0.02 |
| policy_mean | ppo_res_e10 | -0.14 / -0.07 / +0.01 |
| policy_mean | ppo_res_lstm | -0.06 / -0.09 / -0.04 |
| policy_mean | ppo_ressched_e10 | -0.18* / -0.18* / -0.01 |
| beyond_mean | ppo_res_e10 | +0.35* / +0.17 / +0.16 |
| beyond_mean | ppo_res_lstm | +0.14 / +0.22* / +0.02 |
| beyond_mean | ppo_ressched_e10 | +0.23* / +0.17* / +0.09 |
| vs_bar_det | ppo_res_e10 | +0.18 / +0.07 / +0.14 |
| vs_bar_det | ppo_res_lstm | +0.05 / +0.10 / -0.06 |
| vs_bar_det | ppo_ressched_e10 | +0.02 / -0.03 / +0.05 |
| vs_bar_sampled | ppo_res_e10 | +0.13 / +0.11 / +0.05 |
| vs_bar_sampled | ppo_res_lstm | +0.07 / +0.19 / -0.02 |
| vs_bar_sampled | ppo_ressched_e10 | +0.12 / +0.08 / -0.06 |
| vs_best10_det | ppo_res_e10 | +0.14 / +0.03 / +0.10 |
| vs_best10_det | ppo_res_lstm | +0.01 / +0.07 / -0.10 |
| vs_best10_det | ppo_ressched_e10 | -0.02 / -0.07 / +0.01 |
| total_det | ppo_res_e10 | +0.43* / +0.32* / +0.39* |
| total_det | ppo_res_lstm | +0.30* / +0.35* / +0.19* |
| total_det | ppo_ressched_e10 | +0.27* / +0.21* / +0.30* |
| partial_in_det | ppo_res_e10 | +0.05 / -0.03 / +0.20* |
| partial_in_det | ppo_res_lstm | +0.10 / +0.03 / -0.15 |
| partial_in_det | ppo_ressched_e10 | -0.05 / +0.00 / -0.00 |
| partial_rs_det | ppo_res_e10 | +0.13 / -0.11 / +0.08 |
| partial_rs_det | ppo_res_lstm | -0.12 / +0.01 / +0.02 |
| partial_rs_det | ppo_ressched_e10 | -0.08 / -0.13 / -0.04 |
| partial_in_sampled | ppo_res_e10 | +0.27* / +0.11 / +0.18* |
| partial_in_sampled | ppo_res_lstm | +0.08 / +0.20 / +0.11 |
| partial_in_sampled | ppo_ressched_e10 | +0.02 / +0.04 / +0.04 |
| partial_rs_sampled | ppo_res_e10 | -0.16 / +0.06 / +0.02 |
| partial_rs_sampled | ppo_res_lstm | -0.06 / +0.10 / +0.01 |
| partial_rs_sampled | ppo_ressched_e10 | -0.00 / +0.10 / +0.01 |
| vs_schedule_det | ppo_res_e10 | +0.18 / +0.07 / +0.14 |
| vs_schedule_det | ppo_res_lstm | +0.05 / +0.10 / -0.06 |
| vs_schedule_det | ppo_ressched_e10 | +0.02 / -0.03 / +0.05 |
| vs_schedule_sampled | ppo_res_e10 | +0.13 / +0.11 / +0.05 |
| vs_schedule_sampled | ppo_res_lstm | +0.07 / +0.19 / -0.02 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.12 / +0.08 / -0.06 |
| event_clock | ppo_res_e10 | -0.07 / +0.18 / +0.16 |
| event_clock | ppo_res_lstm | +0.08 / +0.27* / -0.13 |
| event_clock | ppo_ressched_e10 | +0.09 / +0.10 / -0.05 |
| feedback_event_det | ppo_res_e10 | +0.12 / -0.16 / +0.05 |
| feedback_event_det | ppo_res_lstm | -0.04 / -0.19 / -0.02 |
| feedback_event_det | ppo_ressched_e10 | -0.21* / -0.28* / +0.13 |
| partial_in_event_det | ppo_res_e10 | +0.12 / +0.03 / -0.05 |
| partial_in_event_det | ppo_res_lstm | -0.01 / -0.16 / -0.06 |
| partial_in_event_det | ppo_ressched_e10 | -0.07 / -0.28* / +0.01 |
| partial_rs_event_det | ppo_res_e10 | +0.02 / -0.01 / +0.20* |
| partial_rs_event_det | ppo_res_lstm | +0.01 / -0.20* / -0.09 |
| partial_rs_event_det | ppo_ressched_e10 | -0.22 / -0.21 / +0.15 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | -0.79 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | -0.86 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | -0.75 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | -0.82 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | -0.92 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | -0.92 |
| PRin | prin_ppo_res_e10_s3_tf | 0.00 | -0.83 |
| PRin | prin_ppo_res_e10_s4_tf | 0.00 | -0.76 |
| PRin | prin_ppo_res_e10_s5_tf | 0.00 | -1.08 |
| PRin | prin_ppo_res_lstm_s3_tf | 0.00 | -0.87 |
| PRin | prin_ppo_res_lstm_s4_tf | 0.00 | -0.83 |
| PRin | prin_ppo_res_lstm_s5_tf | 0.00 | -1.06 |
| PRin | prin_ppo_ressched_e10_s3_tf | 0.00 | -0.83 |
| PRin | prin_ppo_ressched_e10_s4_tf | 0.00 | -0.70 |
| PRin | prin_ppo_ressched_e10_s5_tf | 0.00 | -0.79 |
| PRinev | prinev_ppo_res_e10_s3_tf | 0.00 | -0.69 |
| PRinev | prinev_ppo_res_e10_s4_tf | 0.00 | -0.63 |
| PRinev | prinev_ppo_res_e10_s5_tf | 0.00 | -0.86 |
| PRinev | prinev_ppo_res_lstm_s3_tf | 0.00 | -0.79 |
| PRinev | prinev_ppo_res_lstm_s4_tf | 0.00 | -0.58 |
| PRinev | prinev_ppo_res_lstm_s5_tf | 0.00 | -0.97 |
| PRinev | prinev_ppo_ressched_e10_s3_tf | 0.00 | -0.68 |
| PRinev | prinev_ppo_ressched_e10_s4_tf | 0.00 | -0.80 |
| PRinev | prinev_ppo_ressched_e10_s5_tf | 0.00 | -0.93 |
| PRinyk | prinyk_ppo_res_e10_s3_tf | 0.00 | -0.90 |
| PRinyk | prinyk_ppo_res_e10_s4_tf | 0.00 | -0.96 |
| PRinyk | prinyk_ppo_res_e10_s5_tf | 0.00 | -1.01 |
| PRinyk | prinyk_ppo_res_lstm_s3_tf | 0.00 | -0.95 |
| PRinyk | prinyk_ppo_res_lstm_s4_tf | 0.00 | -0.95 |
| PRinyk | prinyk_ppo_res_lstm_s5_tf | 0.00 | -1.02 |
| PRinyk | prinyk_ppo_ressched_e10_s3_tf | 0.00 | -0.75 |
| PRinyk | prinyk_ppo_ressched_e10_s4_tf | 0.00 | -0.85 |
| PRinyk | prinyk_ppo_ressched_e10_s5_tf | 0.00 | -0.93 |
| PRrs | prrs_ppo_res_e10_s3_tf | 0.00 | -0.79 |
| PRrs | prrs_ppo_res_e10_s4_tf | 0.00 | -0.74 |
| PRrs | prrs_ppo_res_e10_s5_tf | 0.00 | -0.69 |
| PRrs | prrs_ppo_res_lstm_s3_tf | 0.00 | -0.89 |
| PRrs | prrs_ppo_res_lstm_s4_tf | 0.00 | -0.73 |
| PRrs | prrs_ppo_res_lstm_s5_tf | 0.00 | -0.84 |
| PRrs | prrs_ppo_ressched_e10_s3_tf | 0.00 | -0.82 |
| PRrs | prrs_ppo_ressched_e10_s4_tf | 0.00 | -0.82 |
| PRrs | prrs_ppo_ressched_e10_s5_tf | 0.00 | -0.88 |
| PRrsev | prrsev_ppo_res_e10_s3_tf | 0.00 | -0.71 |
| PRrsev | prrsev_ppo_res_e10_s4_tf | 0.00 | -0.77 |
| PRrsev | prrsev_ppo_res_e10_s5_tf | 0.00 | -0.80 |
| PRrsev | prrsev_ppo_res_lstm_s3_tf | 0.00 | -0.93 |
| PRrsev | prrsev_ppo_res_lstm_s4_tf | 0.00 | -0.72 |
| PRrsev | prrsev_ppo_res_lstm_s5_tf | 0.00 | -0.89 |
| PRrsev | prrsev_ppo_ressched_e10_s3_tf | 0.00 | -0.73 |
| PRrsev | prrsev_ppo_ressched_e10_s4_tf | 0.00 | -0.74 |
| PRrsev | prrsev_ppo_ressched_e10_s5_tf | 0.00 | -0.93 |
| PRrsyk | prrsyk_ppo_res_e10_s3_tf | 0.00 | -0.68 |
| PRrsyk | prrsyk_ppo_res_e10_s4_tf | 0.00 | -0.78 |
| PRrsyk | prrsyk_ppo_res_e10_s5_tf | 0.00 | -0.91 |
| PRrsyk | prrsyk_ppo_res_lstm_s3_tf | 0.00 | -0.93 |
| PRrsyk | prrsyk_ppo_res_lstm_s4_tf | 0.00 | -0.86 |
| PRrsyk | prrsyk_ppo_res_lstm_s5_tf | 0.00 | -0.96 |
| PRrsyk | prrsyk_ppo_ressched_e10_s3_tf | 0.00 | -0.84 |
| PRrsyk | prrsyk_ppo_ressched_e10_s4_tf | 0.00 | -0.88 |
| PRrsyk | prrsyk_ppo_ressched_e10_s5_tf | 0.00 | -0.93 |
| R3ev | rpev_ppo_res_e10_s3_tf | 0.00 | -0.69 |
| R3ev | rpev_ppo_res_e10_s4_tf | 0.00 | -0.68 |
| R3ev | rpev_ppo_res_e10_s5_tf | 0.00 | -0.80 |
| R3ev | rpev_ppo_res_lstm_s3_tf | 0.00 | -0.74 |
| R3ev | rpev_ppo_res_lstm_s4_tf | 0.00 | -0.71 |
| R3ev | rpev_ppo_res_lstm_s5_tf | 0.00 | -0.96 |
| R3ev | rpev_ppo_ressched_e10_s3_tf | 0.00 | -0.67 |
| R3ev | rpev_ppo_ressched_e10_s4_tf | 0.00 | -0.78 |
| R3ev | rpev_ppo_ressched_e10_s5_tf | 0.00 | -0.87 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -1.06 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.11 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -1.07 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -1.13 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -1.09 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -1.10 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | -1.12 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | -1.25 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | -1.06 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.83 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.87 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -1.06 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.85 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.93 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -1.06 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | -0.70 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | -0.81 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | -0.91 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.99 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -1.03 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -1.03 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -1.04 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.98 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -1.08 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | -0.76 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | -0.72 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | -0.96 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.35* |
| schedule_tuned | - | +0.26* |
| schedule_replay | ppo_res_e10 | +0.18* / +0.15 / -0.04 |
| schedule_replay | ppo_res_lstm | +0.17 / +0.09 / -0.05 |
| schedule_replay | ppo_ressched_e10 | +0.32* / +0.21* / +0.10 |
| discovery | ppo_res_e10 | -0.08 / -0.11 / -0.30* |
| discovery | ppo_res_lstm | -0.09 / -0.17* / -0.31* |
| discovery | ppo_ressched_e10 | +0.05 / -0.05 / -0.16 |
| feedback_det | ppo_res_e10 | +0.19* / +0.01 / +0.28* |
| feedback_det | ppo_res_lstm | +0.00 / +0.20* / +0.10 |
| feedback_det | ppo_ressched_e10 | -0.09 / +0.05 / -0.00 |
| feedback_sampled | ppo_res_e10 | +0.41* / +0.25* / +0.32* |
| feedback_sampled | ppo_res_lstm | +0.19* / +0.24* / +0.19* |
| feedback_sampled | ppo_ressched_e10 | -0.09 / -0.10 / +0.05 |
| noise | ppo_res_e10 | -0.15* / -0.16* / +0.03 |
| noise | ppo_res_lstm | -0.20* / -0.05 / -0.01 |
| noise | ppo_ressched_e10 | -0.06 / +0.09 / -0.05 |
| policy_mean | ppo_res_e10 | -0.05 / -0.09 / -0.06 |
| policy_mean | ppo_res_lstm | -0.12 / -0.07 / -0.08 |
| policy_mean | ppo_ressched_e10 | -0.11 / -0.24* / -0.05 |
| beyond_mean | ppo_res_e10 | +0.42* / +0.25* / +0.29* |
| beyond_mean | ppo_res_lstm | +0.29* / +0.37* / +0.13 |
| beyond_mean | ppo_ressched_e10 | +0.33* / +0.50* / +0.15 |
| vs_bar_det | ppo_res_e10 | +0.12 / -0.10 / -0.03 |
| vs_bar_det | ppo_res_lstm | -0.09 / +0.03 / -0.21* |
| vs_bar_det | ppo_ressched_e10 | -0.04 / -0.00 / -0.16 |
| vs_bar_sampled | ppo_res_e10 | +0.18 / -0.03 / +0.05 |
| vs_bar_sampled | ppo_res_lstm | -0.10 / +0.01 / -0.13* |
| vs_bar_sampled | ppo_ressched_e10 | -0.10 / -0.07 / -0.16* |
| vs_best10_det | ppo_res_e10 | +0.24* / +0.02 / +0.10 |
| vs_best10_det | ppo_res_lstm | +0.03 / +0.16 / -0.09 |
| vs_best10_det | ppo_ressched_e10 | +0.08 / +0.12 / -0.04 |
| total_det | ppo_res_e10 | +0.73* / +0.51* / +0.59* |
| total_det | ppo_res_lstm | +0.53* / +0.65* / +0.40* |
| total_det | ppo_ressched_e10 | +0.58* / +0.61* / +0.45* |
| partial_in_det | ppo_res_e10 | +0.19* / -0.09 / +0.30* |
| partial_in_det | ppo_res_lstm | +0.02 / +0.11 / +0.09 |
| partial_in_det | ppo_ressched_e10 | +0.04 / -0.05 / -0.13* |
| partial_rs_det | ppo_res_e10 | +0.15 / -0.11 / -0.09 |
| partial_rs_det | ppo_res_lstm | +0.04 / +0.01 / -0.13 |
| partial_rs_det | ppo_ressched_e10 | +0.02 / +0.07 / -0.04 |
| partial_in_sampled | ppo_res_e10 | +0.33* / +0.18* / +0.31* |
| partial_in_sampled | ppo_res_lstm | +0.10 / +0.21* / +0.13* |
| partial_in_sampled | ppo_ressched_e10 | -0.11 / +0.03 / +0.01 |
| partial_rs_sampled | ppo_res_e10 | +0.11 / -0.00 / +0.20* |
| partial_rs_sampled | ppo_res_lstm | +0.07 / +0.12 / +0.07 |
| partial_rs_sampled | ppo_ressched_e10 | -0.02 / +0.06 / +0.02 |
| vs_schedule_det | ppo_res_e10 | +0.12 / -0.10 / -0.03 |
| vs_schedule_det | ppo_res_lstm | -0.09 / +0.03 / -0.21* |
| vs_schedule_det | ppo_ressched_e10 | -0.04 / -0.00 / -0.16 |
| vs_schedule_sampled | ppo_res_e10 | +0.18 / -0.03 / +0.05 |
| vs_schedule_sampled | ppo_res_lstm | -0.10 / +0.01 / -0.13 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.10 / -0.07 / -0.16* |
| event_clock | ppo_res_e10 | +0.14 / +0.18 / +0.25* |
| event_clock | ppo_res_lstm | +0.11 / +0.21* / +0.11 |
| event_clock | ppo_ressched_e10 | +0.03 / +0.02 / +0.05 |
| feedback_event_det | ppo_res_e10 | +0.05 / -0.17 / +0.02 |
| feedback_event_det | ppo_res_lstm | -0.11 / -0.01 / -0.01 |
| feedback_event_det | ppo_ressched_e10 | -0.12 / +0.03 / -0.05 |
| partial_in_event_det | ppo_res_e10 | +0.06 / -0.23* / +0.08 |
| partial_in_event_det | ppo_res_lstm | -0.05 / -0.14 / +0.00 |
| partial_in_event_det | ppo_ressched_e10 | -0.12 / +0.04 / +0.02 |
| partial_rs_event_det | ppo_res_e10 | +0.07 / -0.09 / +0.02 |
| partial_rs_event_det | ppo_res_lstm | +0.08 / -0.00 / -0.08 |
| partial_rs_event_det | ppo_ressched_e10 | -0.06 / -0.01 / +0.02 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.93 | 7.57 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.95 | 7.66 |
| R4det | ppo_ressched_e10_s4_tf | 0.98 | 7.89 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.98 | 7.89 |
| R4det | ppo_ressched_e10_s5_tf | 0.85 | 7.01 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.93 | 7.57 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.95 | 7.68 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.95 | 7.67 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.93 | 7.56 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.87 | 7.12 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.95 | 7.68 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.80 | 6.70 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.98 | 7.89 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.67 | 5.74 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.92 | 7.46 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.85 | 7.02 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.92 | 7.46 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.88 | 7.23 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.88 | 7.23 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.90 | 7.34 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.88 | 7.24 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.95 | 7.68 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.95 | 7.68 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.90 | 7.35 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.85 | 7.02 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.88 | 7.24 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.83 | 6.91 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.87 | 7.13 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.98 | 7.89 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.93 | 7.57 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.95 | 7.67 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.95 | 7.68 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.95 | 7.68 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +8.66* |
| schedule_tuned | - | +0.91* |
| schedule_replay | ppo_res_e10 | +0.37 / +0.80* / +0.57 |
| schedule_replay | ppo_res_lstm | +0.58 / +0.68 / +0.59 |
| schedule_replay | ppo_ressched_e10 | +1.02* / +1.02* / +0.69 |
| discovery | ppo_res_e10 | -0.55 / -0.11 / -0.34 |
| discovery | ppo_res_lstm | -0.33 / -0.23 / -0.32 |
| discovery | ppo_ressched_e10 | +0.11 / +0.11 / -0.22 |
| feedback_det | ppo_res_e10 | +0.32 / +0.32 / +0.55 |
| feedback_det | ppo_res_lstm | +0.10 / +0.23 / +0.43 |
| feedback_det | ppo_ressched_e10 | -0.11 / +0.21 / -0.33 |
| feedback_sampled | ppo_res_e10 | +0.31 / +0.22 / +0.44 |
| feedback_sampled | ppo_res_lstm | -0.54 / -0.24 / -0.01 |
| feedback_sampled | ppo_ressched_e10 | -0.01 / +0.22 / -0.11 |
| noise | ppo_res_e10 | +0.00 / -0.22 / -0.32 |
| noise | ppo_res_lstm | -0.10 / +0.55 / +0.32 |
| noise | ppo_ressched_e10 | -0.01 / -0.00 / +0.33 |
| policy_mean | ppo_res_e10 | +1.02* / +1.02* / +0.90* |
| policy_mean | ppo_res_lstm | +0.47 / +1.02* / +0.05 |
| policy_mean | ppo_ressched_e10 | +1.24* / -0.92 / +0.80* |
| beyond_mean | ppo_res_e10 | -0.33 / +0.11 / +0.22 |
| beyond_mean | ppo_res_lstm | +0.21 / -0.11 / +0.97* |
| beyond_mean | ppo_ressched_e10 | -0.32 / +2.15* / -0.45 |
| vs_bar_det | ppo_res_e10 | -0.22 / +0.21 / +0.22 |
| vs_bar_det | ppo_res_lstm | -0.23 / -0.00 / +0.11 |
| vs_bar_det | ppo_ressched_e10 | -0.00 / +0.32 / -0.55 |
| vs_bar_sampled | ppo_res_e10 | -0.23 / -0.11 / -0.22 |
| vs_bar_sampled | ppo_res_lstm | -0.97* / +0.08 / -0.01 |
| vs_bar_sampled | ppo_ressched_e10 | +0.10 / +0.32 / -0.00 |
| vs_best10_det | ppo_res_e10 | -0.32 / +0.11 / +0.11 |
| vs_best10_det | ppo_res_lstm | -0.34 / -0.10 / +0.01 |
| vs_best10_det | ppo_ressched_e10 | -0.10 / +0.22 / -0.66 |
| total_det | ppo_res_e10 | +9.35* / +9.78* / +9.78* |
| total_det | ppo_res_lstm | +9.33* / +9.57* / +9.68* |
| total_det | ppo_ressched_e10 | +9.57* / +9.89* / +9.01* |
| vs_schedule_det | ppo_res_e10 | -0.22 / +0.21 / +0.22 |
| vs_schedule_det | ppo_res_lstm | -0.23 / -0.00 / +0.11 |
| vs_schedule_det | ppo_ressched_e10 | -0.00 / +0.32 / -0.55 |
| vs_schedule_sampled | ppo_res_e10 | -0.23 / -0.11 / -0.22 |
| vs_schedule_sampled | ppo_res_lstm | -0.97* / +0.08 / -0.01 |
| vs_schedule_sampled | ppo_ressched_e10 | +0.10 / +0.32 / -0.00 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.96 | 7.74 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.96 | 7.74 |
| R4det | ppo_ressched_e10_s4_tf | 0.97 | 7.81 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.97 | 7.81 |
| R4det | ppo_ressched_e10_s5_tf | 0.95 | 7.67 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.98 | 7.87 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.93 | 7.54 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.90 | 7.34 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.93 | 7.53 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.98 | 7.85 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.95 | 7.66 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.95 | 7.65 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.96 | 7.74 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.87 | 7.09 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.97 | 7.80 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.94 | 7.61 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.94 | 7.60 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.94 | 7.61 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.94 | 7.61 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.98 | 7.87 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.98 | 7.87 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.96 | 7.74 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.98 | 7.87 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.95 | 7.68 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.93 | 7.54 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.98 | 7.86 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.96 | 7.74 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.95 | 7.65 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.99 | 7.94 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.96 | 7.73 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.94 | 7.61 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.94 | 7.60 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.94 | 7.61 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +9.41* |
| schedule_tuned | - | +0.35 |
| schedule_replay | ppo_res_e10 | +0.09 / +0.08 / +0.09 |
| schedule_replay | ppo_res_lstm | +0.09 / +0.35 / +0.35 |
| schedule_replay | ppo_ressched_e10 | +0.22 / +0.35 / +0.16 |
| discovery | ppo_res_e10 | -0.26 / -0.27 / -0.26 |
| discovery | ppo_res_lstm | -0.26 / -0.00 / -0.00 |
| discovery | ppo_ressched_e10 | -0.13 / +0.00 / -0.19 |
| feedback_det | ppo_res_e10 | +0.06 / -0.06 / +0.00 |
| feedback_det | ppo_res_lstm | +0.13 / +0.00 / -0.06 |
| feedback_det | ppo_ressched_e10 | +0.00 / -0.06 / -0.00 |
| feedback_sampled | ppo_res_e10 | +0.07 / -0.12 / -0.07 |
| feedback_sampled | ppo_res_lstm | +0.02 / -0.33* / -0.06 |
| feedback_sampled | ppo_ressched_e10 | +0.13 / +0.21 / +0.26 |
| noise | ppo_res_e10 | -0.07 / +0.26* / +0.13 |
| noise | ppo_res_lstm | +0.05 / +0.07 / -0.14 |
| noise | ppo_ressched_e10 | -0.13 / -0.27 / -0.07 |
| policy_mean | ppo_res_e10 | +0.02 / -0.18 / +0.01 |
| policy_mean | ppo_res_lstm | +0.33* / +0.14 / +0.13 |
| policy_mean | ppo_ressched_e10 | +0.22 / -0.43 / +0.28 |
| beyond_mean | ppo_res_e10 | +0.14 / +0.20 / +0.08 |
| beyond_mean | ppo_res_lstm | -0.11 / +0.21 / +0.16 |
| beyond_mean | ppo_ressched_e10 | -0.00 / +0.71* / -0.13 |
| vs_bar_det | ppo_res_e10 | -0.20 / -0.33 / -0.26 |
| vs_bar_det | ppo_res_lstm | -0.13 / -0.00 / -0.06 |
| vs_bar_det | ppo_ressched_e10 | -0.13 / -0.06 / -0.20 |
| vs_bar_sampled | ppo_res_e10 | -0.26 / -0.13 / -0.20 |
| vs_bar_sampled | ppo_res_lstm | -0.20 / -0.26 / -0.20 |
| vs_bar_sampled | ppo_ressched_e10 | -0.13 / -0.07 / -0.00 |
| vs_best10_det | ppo_res_e10 | +0.00 / -0.13 / -0.06 |
| vs_best10_det | ppo_res_lstm | +0.06 / +0.19 / +0.13 |
| vs_best10_det | ppo_ressched_e10 | +0.07 / +0.13 / -0.00 |
| total_det | ppo_res_e10 | +9.56* / +9.43* / +9.50* |
| total_det | ppo_res_lstm | +9.62* / +9.75* / +9.69* |
| total_det | ppo_ressched_e10 | +9.63* / +9.69* / +9.56* |
| vs_schedule_det | ppo_res_e10 | -0.20 / -0.33 / -0.26 |
| vs_schedule_det | ppo_res_lstm | -0.13 / -0.00 / -0.06 |
| vs_schedule_det | ppo_ressched_e10 | -0.13 / -0.06 / -0.20 |
| vs_schedule_sampled | ppo_res_e10 | -0.26 / -0.13 / -0.20 |
| vs_schedule_sampled | ppo_res_lstm | -0.20 / -0.26 / -0.20 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.13 / -0.07 / -0.00 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 0.31 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 0.32 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 0.34 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 0.34 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 0.34 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 0.32 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -0.94 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.01 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | 0.31 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | 0.33 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | 0.30 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | 0.31 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 0.33 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.33 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.35 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.36 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.33 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 0.31 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.36 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 0.32 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | -0.01 |
| schedule_tuned | - | +0.02 |
| schedule_replay | ppo_res_e10 | +0.01 / +0.01 / +0.01 |
| schedule_replay | ppo_res_lstm | +0.03* / +0.02* / +0.01 |
| schedule_replay | ppo_ressched_e10 | -0.01 / +0.02 / +0.01 |
| discovery | ppo_res_e10 | -0.01 / -0.00 / -0.01 |
| discovery | ppo_res_lstm | +0.01 / +0.00 / -0.01 |
| discovery | ppo_ressched_e10 | -0.03* / +0.00 / -0.00 |
| feedback_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| feedback_det | ppo_res_lstm | -0.01 / -0.00 / +0.01 |
| feedback_det | ppo_ressched_e10 | +0.00 / +0.01 / +0.01 |
| feedback_sampled | ppo_res_e10 | +0.01 / -0.02 / -0.01 |
| feedback_sampled | ppo_res_lstm | +0.01 / +0.01 / +0.01 |
| feedback_sampled | ppo_ressched_e10 | +0.01 / -0.02* / -0.00 |
| noise | ppo_res_e10 | +0.00 / +0.02* / +0.03* |
| noise | ppo_res_lstm | -0.01 / +0.00 / +0.01 |
| noise | ppo_ressched_e10 | -0.01 / +0.03 / -0.01 |
| policy_mean | ppo_res_e10 | +0.01 / -1.26* / -0.33* |
| policy_mean | ppo_res_lstm | +0.01 / +0.02* / +0.02 |
| policy_mean | ppo_ressched_e10 | -0.01 / +0.01 / -0.02 |
| beyond_mean | ppo_res_e10 | +0.01 / +1.28* / +0.34* |
| beyond_mean | ppo_res_lstm | +0.01 / -0.00 / +0.00 |
| beyond_mean | ppo_ressched_e10 | +0.00 / +0.01 / +0.04 |
| vs_bar_det | ppo_res_e10 | +0.01 / +0.00 / -0.01 |
| vs_bar_det | ppo_res_lstm | -0.00 / -0.00 / -0.00 |
| vs_bar_det | ppo_ressched_e10 | -0.02* / +0.01 / +0.00 |
| vs_bar_sampled | ppo_res_e10 | +0.01 / -0.00 / +0.01 |
| vs_bar_sampled | ppo_res_lstm | +0.01 / +0.01 / +0.01 |
| vs_bar_sampled | ppo_ressched_e10 | -0.02* / +0.00 / -0.02 |
| vs_best10_det | ppo_res_e10 | +0.01 / +0.00 / -0.01 |
| vs_best10_det | ppo_res_lstm | -0.00 / -0.00 / -0.00 |
| vs_best10_det | ppo_ressched_e10 | -0.02* / +0.01 / +0.00 |
| total_det | ppo_res_e10 | +0.01 / +0.00 / -0.00 |
| total_det | ppo_res_lstm | -0.00 / +0.00 / +0.00 |
| total_det | ppo_ressched_e10 | -0.02 / +0.01 / +0.00 |
| vs_schedule_det | ppo_res_e10 | +0.01 / +0.00 / -0.01 |
| vs_schedule_det | ppo_res_lstm | -0.00 / -0.00 / -0.00 |
| vs_schedule_det | ppo_ressched_e10 | -0.02* / +0.01 / +0.00 |
| vs_schedule_sampled | ppo_res_e10 | +0.01 / -0.00 / +0.01 |
| vs_schedule_sampled | ppo_res_lstm | +0.01 / +0.01 / +0.01 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.02* / +0.00 / -0.02 |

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
| R4det | ppo_ressched_e10_s3_tf | 0.00 | 0.35 |
| R4sampled | ppo_ressched_e10_s3_tf_stoch | 0.00 | 0.32 |
| R4det | ppo_ressched_e10_s4_tf | 0.00 | 0.38 |
| R4sampled | ppo_ressched_e10_s4_tf_stoch | 0.00 | 0.33 |
| R4det | ppo_ressched_e10_s5_tf | 0.00 | 0.35 |
| R4sampled | ppo_ressched_e10_s5_tf_stoch | 0.00 | 0.30 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.32 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.02 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -0.48 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.32 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_ressched_e10_s3_tf | 0.00 | 0.32 |
| R1p | rpmean_ppo_ressched_e10_s4_tf | 0.00 | 0.34 |
| R1p | rpmean_ppo_ressched_e10_s5_tf | 0.00 | 0.06 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.37 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.28 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.25 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.32 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.36 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.35 |
| R3a | rpmed_ppo_ressched_e10_s3_tf | 0.00 | 0.35 |
| R3a | rpmed_ppo_ressched_e10_s4_tf | 0.00 | 0.39 |
| R3a | rpmed_ppo_ressched_e10_s5_tf | 0.00 | 0.37 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.34 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.26 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.32 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.36 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.41 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.37 |
| R3b | rpyoke_ppo_ressched_e10_s3_tf | 0.00 | 0.25 |
| R3b | rpyoke_ppo_ressched_e10_s4_tf | 0.00 | 0.31 |
| R3b | rpyoke_ppo_ressched_e10_s5_tf | 0.00 | 0.34 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.17* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | +0.03 / -0.05 / -0.08* |
| schedule_replay | ppo_res_lstm | -0.01 / +0.03 / +0.01 |
| schedule_replay | ppo_ressched_e10 | +0.02 / +0.06 / +0.04 |
| discovery | ppo_res_e10 | +0.03 / -0.06 / -0.08* |
| discovery | ppo_res_lstm | -0.01 / +0.03 / +0.01 |
| discovery | ppo_ressched_e10 | +0.02 / +0.05 / +0.03 |
| feedback_det | ppo_res_e10 | -0.01 / +0.06 / +0.09* |
| feedback_det | ppo_res_lstm | +0.03 / +0.01 / -0.01 |
| feedback_det | ppo_ressched_e10 | -0.01 / -0.01 / -0.02 |
| feedback_sampled | ppo_res_e10 | -0.06 / -0.02 / -0.00 |
| feedback_sampled | ppo_res_lstm | -0.02 / -0.04 / -0.03 |
| feedback_sampled | ppo_ressched_e10 | +0.07 / +0.01 / -0.04 |
| noise | ppo_res_e10 | -0.03 / -0.02 / +0.07* |
| noise | ppo_res_lstm | +0.03 / +0.04 / +0.02 |
| noise | ppo_ressched_e10 | -0.10* / -0.08* / -0.03 |
| policy_mean | ppo_res_e10 | -0.01 / -1.35* / -0.81* |
| policy_mean | ppo_res_lstm | -0.02 / +0.01 / +0.01 |
| policy_mean | ppo_ressched_e10 | -0.01 / +0.01 / -0.27* |
| beyond_mean | ppo_res_e10 | +0.04 / +1.36* / +0.81* |
| beyond_mean | ppo_res_lstm | +0.04 / +0.03 / +0.00 |
| beyond_mean | ppo_ressched_e10 | +0.03 / +0.03 / +0.29* |
| vs_bar_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| vs_bar_det | ppo_res_lstm | +0.02 / +0.04 / +0.00 |
| vs_bar_det | ppo_ressched_e10 | +0.01 / +0.04* / +0.01 |
| vs_bar_sampled | ppo_res_e10 | -0.05 / -0.09* / -0.02 |
| vs_bar_sampled | ppo_res_lstm | -0.00 / +0.03* / +0.01 |
| vs_bar_sampled | ppo_ressched_e10 | -0.02 / -0.01 / -0.04 |
| vs_best10_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| vs_best10_det | ppo_res_lstm | +0.02 / +0.04 / +0.00 |
| vs_best10_det | ppo_ressched_e10 | +0.01 / +0.04* / +0.01 |
| total_det | ppo_res_e10 | +0.19* / +0.18* / +0.18* |
| total_det | ppo_res_lstm | +0.19* / +0.21* / +0.18* |
| total_det | ppo_ressched_e10 | +0.18* / +0.22* / +0.18* |
| vs_schedule_det | ppo_res_e10 | +0.02 / +0.00 / +0.00 |
| vs_schedule_det | ppo_res_lstm | +0.02 / +0.04 / +0.00 |
| vs_schedule_det | ppo_ressched_e10 | +0.01 / +0.04* / +0.01 |
| vs_schedule_sampled | ppo_res_e10 | -0.05 / -0.09* / -0.02 |
| vs_schedule_sampled | ppo_res_lstm | -0.00 / +0.03* / +0.01 |
| vs_schedule_sampled | ppo_ressched_e10 | -0.02 / -0.01 / -0.04 |

## lshade_f15_d20 (RastriginRotated), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.61 |
| R1 | static | 0.00 | -0.52 |
| R1 | static_t1 | 0.00 | -0.54 |
| R1 | static_t2 | 0.03 | -0.38 |
| R1 | static_t3 | 0.00 | -0.63 |
| R1 | static_t4 | 0.03 | -0.39 |
| R1 | static_t5 | 0.00 | -0.52 |
| R1 | static_t6 | 0.00 | -0.63 |
| R1 | static_t7 | 0.01 | -0.53 |
| R1 | static_t8 | 0.01 | -0.56 |
| R1 | static_t9 | 0.01 | -0.60 |
| R2 | sched3 | 0.00 | -0.42 |
| R2 | sched3_t1 | 0.00 | -0.30 |
| R2 | sched3_t2 | 0.00 | -0.47 |
| R2 | sched3_t3 | 0.00 | -0.35 |
| R2 | sched3_t4 | 0.00 | -0.61 |
| R2 | sched3_t5 | 0.00 | -0.50 |
| R2 | sched3_t6 | 0.00 | -0.33 |
| R2 | sched3_t7 | 0.00 | -0.48 |
| R2 | sched3_t8 | 0.00 | -0.42 |
| R2 | sched3_t9 | 0.00 | -0.52 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -0.73 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | -0.72 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -0.71 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -0.72 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -0.67 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -0.66 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | -0.38 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -0.42 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -0.31 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | -0.42 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | -0.37 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | -0.43 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -1.37 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.71 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -1.10 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.01 | -0.59 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -0.69 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -0.69 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -0.71 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -0.72 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -0.67 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -0.36 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -0.31 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -0.27 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -0.72 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -0.73 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -0.70 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -0.43 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -0.43 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -0.47 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.08* |
| schedule_tuned | - | +0.23* |
| schedule_replay | ppo_res_e10 | -0.19* / -0.20* / -0.15* |
| schedule_replay | ppo_res_lstm | +0.16* / +0.22* / +0.26* |
| discovery | ppo_res_e10 | -0.41* / -0.42* / -0.37* |
| discovery | ppo_res_lstm | -0.07 / -0.01 / +0.03 |
| feedback_det | ppo_res_e10 | -0.02 / +0.01 / -0.00 |
| feedback_det | ppo_res_lstm | -0.02 / -0.01 / -0.10 |
| feedback_sampled | ppo_res_e10 | +0.00 / +0.01 / +0.04* |
| feedback_sampled | ppo_res_lstm | +0.02 / +0.01 / +0.04 |
| noise | ppo_res_e10 | -0.01 / -0.01 / -0.03 |
| noise | ppo_res_lstm | -0.07 / -0.12* / -0.21* |
| policy_mean | ppo_res_e10 | -0.84* / -1.19* / -0.58* |
| policy_mean | ppo_res_lstm | -0.07 / -0.16* / -0.17* |
| beyond_mean | ppo_res_e10 | +0.64* / +1.00* / +0.43* |
| beyond_mean | ppo_res_lstm | +0.21* / +0.37* / +0.32* |
| vs_bar_det | ppo_res_e10 | -0.44* / -0.41* / -0.37* |
| vs_bar_det | ppo_res_lstm | -0.09 / -0.02 / -0.07 |
| vs_bar_sampled | ppo_res_e10 | -0.42* / -0.42* / -0.36* |
| vs_bar_sampled | ppo_res_lstm | -0.12 / -0.12* / -0.14* |
| vs_best10_det | ppo_res_e10 | -0.44* / -0.41* / -0.37* |
| vs_best10_det | ppo_res_lstm | -0.09 / -0.02 / -0.07 |
| total_det | ppo_res_e10 | -0.12* / -0.10* / -0.06* |
| total_det | ppo_res_lstm | +0.22* / +0.29* / +0.24* |
| vs_schedule_det | ppo_res_e10 | -0.44* / -0.41* / -0.37* |
| vs_schedule_det | ppo_res_lstm | -0.09 / -0.02 / -0.07 |
| vs_schedule_sampled | ppo_res_e10 | -0.42* / -0.42* / -0.36* |
| vs_schedule_sampled | ppo_res_lstm | -0.12 / -0.12* / -0.14* |

## lshade_f16_d20 (Weierstrass), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.56 |
| R1 | static | 0.00 | 0.50 |
| R1 | static_t1 | 0.00 | 0.51 |
| R1 | static_t2 | 0.00 | 0.39 |
| R1 | static_t3 | 0.00 | 0.45 |
| R1 | static_t4 | 0.00 | 0.53 |
| R1 | static_t5 | 0.00 | 0.59 |
| R1 | static_t6 | 0.00 | 0.46 |
| R1 | static_t7 | 0.00 | 0.59 |
| R1 | static_t8 | 0.00 | 0.55 |
| R1 | static_t9 | 0.00 | 0.46 |
| R2 | sched3 | 0.00 | 1.04 |
| R2 | sched3_t1 | 0.00 | 1.45 |
| R2 | sched3_t2 | 0.03 | 1.52 |
| R2 | sched3_t3 | 0.04 | 1.86 |
| R2 | sched3_t4 | 0.04 | 1.61 |
| R2 | sched3_t5 | 0.01 | 1.36 |
| R2 | sched3_t6 | 0.02 | 1.12 |
| R2 | sched3_t7 | 0.06 | 1.69 |
| R2 | sched3_t8 | 0.01 | 1.32 |
| R2 | sched3_t9 | 0.00 | 1.31 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 1.57 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 1.44 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 1.45 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 1.48 |
| R4det | ppo_res_e10_s5_tf | 0.01 | 1.52 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.01 | 1.33 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 1.66 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.01 | 1.48 |
| R4det | ppo_res_lstm_s4_tf | 0.04 | 1.91 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.03 | 1.97 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 1.31 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.01 | 1.34 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.28 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.31 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.28 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.44 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.27 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.33 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 1.79 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 1.26 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 1.11 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 1.72 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.02 | 2.02 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 1.47 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 1.62 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 1.11 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 1.09 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 1.35 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.03 | 1.83 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 1.30 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.95* |
| schedule_tuned | - | +1.13* |
| schedule_replay | ppo_res_e10 | +1.40* / +0.87* / +0.73* |
| schedule_replay | ppo_res_lstm | +1.34* / +1.63* / +1.08* |
| discovery | ppo_res_e10 | +0.27 / -0.26 / -0.40* |
| discovery | ppo_res_lstm | +0.20 / +0.50* / -0.05 |
| feedback_det | ppo_res_e10 | -0.22 / +0.19 / +0.40* |
| feedback_det | ppo_res_lstm | -0.06 / -0.11 / -0.15 |
| feedback_sampled | ppo_res_e10 | -0.18 / +0.37* / +0.24 |
| feedback_sampled | ppo_res_lstm | +0.13 / +0.13 / +0.04 |
| noise | ppo_res_e10 | -0.17 / -0.15 / -0.02 |
| noise | ppo_res_lstm | -0.37 / -0.19 / -0.16 |
| policy_mean | ppo_res_e10 | -0.10 / -0.08 / -0.10 |
| policy_mean | ppo_res_lstm | +0.06 / -0.12 / -0.06 |
| beyond_mean | ppo_res_e10 | +1.29* / +1.15* / +1.23* |
| beyond_mean | ppo_res_lstm | +1.22* / +1.65* / +0.98* |
| vs_bar_det | ppo_res_e10 | +0.05 / -0.06 / +0.00 |
| vs_bar_det | ppo_res_lstm | +0.15 / +0.40 / -0.21 |
| vs_bar_sampled | ppo_res_e10 | -0.08 / -0.04 / -0.19 |
| vs_bar_sampled | ppo_res_lstm | -0.04 / +0.45 / -0.17 |
| vs_best10_det | ppo_res_e10 | +0.21 / +0.09 / +0.16 |
| vs_best10_det | ppo_res_lstm | +0.30 / +0.55* / -0.05 |
| total_det | ppo_res_e10 | +2.13* / +2.02* / +2.08* |
| total_det | ppo_res_lstm | +2.23* / +2.47* / +1.87* |
| vs_schedule_det | ppo_res_e10 | +0.05 / -0.06 / +0.00 |
| vs_schedule_det | ppo_res_lstm | +0.15 / +0.40 / -0.21 |
| vs_schedule_sampled | ppo_res_e10 | -0.08 / -0.04 / -0.19 |
| vs_schedule_sampled | ppo_res_lstm | -0.04 / +0.45 / -0.17 |

## lshade_f17_d20 (Schaffers10), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.96 | 7.93 |
| R1 | static | 0.98 | 7.98 |
| R1 | static_t1 | 0.97 | 7.92 |
| R1 | static_t2 | 0.98 | 7.93 |
| R1 | static_t3 | 0.99 | 7.99 |
| R1 | static_t4 | 1.00 | 8.00 |
| R1 | static_t5 | 0.95 | 7.93 |
| R1 | static_t6 | 0.94 | 7.93 |
| R1 | static_t7 | 1.00 | 8.00 |
| R1 | static_t8 | 0.92 | 7.89 |
| R1 | static_t9 | 0.97 | 7.95 |
| R2 | sched3 | 0.89 | 7.87 |
| R2 | sched3_t1 | 0.92 | 7.88 |
| R2 | sched3_t2 | 0.87 | 7.52 |
| R2 | sched3_t3 | 0.99 | 7.99 |
| R2 | sched3_t4 | 1.00 | 8.00 |
| R2 | sched3_t5 | 0.91 | 7.86 |
| R2 | sched3_t6 | 0.96 | 7.93 |
| R2 | sched3_t7 | 0.89 | 7.81 |
| R2 | sched3_t8 | 0.92 | 7.90 |
| R2 | sched3_t9 | 0.93 | 7.89 |
| R4det | ppo_res_e10_s3_tf | 0.87 | 7.44 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.92 | 7.72 |
| R4det | ppo_res_e10_s4_tf | 0.75 | 7.21 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.74 | 7.23 |
| R4det | ppo_res_e10_s5_tf | 0.86 | 7.62 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.89 | 7.77 |
| R4det | ppo_res_lstm_s3_tf | 0.96 | 7.89 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.88 | 7.64 |
| R4det | ppo_res_lstm_s4_tf | 0.87 | 7.65 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.88 | 7.71 |
| R4det | ppo_res_lstm_s5_tf | 0.98 | 7.98 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.98 | 7.96 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.96 | 7.85 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.94 | 7.82 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.89 | 7.67 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.96 | 7.94 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.99 | 7.98 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.99 | 7.99 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.83 | 7.39 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.75 | 7.22 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.86 | 7.58 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.96 | 7.88 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.85 | 7.63 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.98 | 7.98 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.89 | 7.50 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.85 | 7.52 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.83 | 7.43 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.95 | 7.89 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.93 | 7.86 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.98 | 7.98 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.06 |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_res_e10 | -0.60* / -0.77* / -0.42* |
| schedule_replay | ppo_res_lstm | -0.11* / -0.36* / -0.02 |
| discovery | ppo_res_e10 | -0.60* / -0.77* / -0.42* |
| discovery | ppo_res_lstm | -0.11* / -0.36* / -0.02 |
| feedback_det | ppo_res_e10 | +0.05 / -0.00 / +0.04 |
| feedback_det | ppo_res_lstm | +0.01 / +0.02 / +0.00 |
| feedback_sampled | ppo_res_e10 | +0.21 / -0.28 / +0.34* |
| feedback_sampled | ppo_res_lstm | -0.25* / -0.15 / -0.01 |
| noise | ppo_res_e10 | +0.11 / +0.30 / -0.14 |
| noise | ppo_res_lstm | +0.01 / +0.23* / +0.00 |
| policy_mean | ppo_res_e10 | -0.14* / -0.17* / -0.32* |
| policy_mean | ppo_res_lstm | -0.05 / -0.01 / +0.00 |
| beyond_mean | ppo_res_e10 | -0.41* / -0.61* / -0.05 |
| beyond_mean | ppo_res_lstm | -0.05 / -0.34* / -0.02 |
| vs_bar_det | ppo_res_e10 | -0.55* / -0.78* / -0.37* |
| vs_bar_det | ppo_res_lstm | -0.10 / -0.34* / -0.02 |
| vs_bar_sampled | ppo_res_e10 | -0.27* / -0.76* / -0.22* |
| vs_bar_sampled | ppo_res_lstm | -0.35* / -0.28* / -0.03 |
| vs_best10_det | ppo_res_e10 | -0.55* / -0.78* / -0.37* |
| vs_best10_det | ppo_res_lstm | -0.10 / -0.34* / -0.02 |
| total_det | ppo_res_e10 | -0.49* / -0.72* / -0.31* |
| total_det | ppo_res_lstm | -0.04 / -0.28* / +0.04 |
| vs_schedule_det | ppo_res_e10 | -0.55* / -0.78* / -0.37* |
| vs_schedule_det | ppo_res_lstm | -0.10 / -0.34* / -0.02 |
| vs_schedule_sampled | ppo_res_e10 | -0.27* / -0.76* / -0.22* |
| vs_schedule_sampled | ppo_res_lstm | -0.35* / -0.28* / -0.03 |

## lshade_f18_d20 (Schaffers1000), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.39 | 6.40 |
| R1 | static | 0.64 | 7.69 |
| R1 | static_t1 | 0.66 | 7.07 |
| R1 | static_t2 | 0.91 | 7.77 |
| R1 | static_t3 | 0.47 | 7.33 |
| R1 | static_t4 | 0.34 | 7.34 |
| R1 | static_t5 | 0.74 | 7.38 |
| R1 | static_t6 | 0.66 | 7.37 |
| R1 | static_t7 | 0.28 | 7.03 |
| R1 | static_t8 | 0.39 | 6.40 |
| R1 | static_t9 | 0.86 | 7.69 |
| R2 | sched3 | 0.83 | 7.62 |
| R2 | sched3_t1 | 0.82 | 7.47 |
| R2 | sched3_t2 | 0.84 | 7.64 |
| R2 | sched3_t3 | 0.85 | 7.58 |
| R2 | sched3_t4 | 0.83 | 7.52 |
| R2 | sched3_t5 | 0.85 | 7.72 |
| R2 | sched3_t6 | 0.88 | 7.78 |
| R2 | sched3_t7 | 0.90 | 7.80 |
| R2 | sched3_t8 | 0.72 | 7.51 |
| R2 | sched3_t9 | 0.86 | 7.69 |
| R4det | ppo_res_e10_s3_tf | 0.14 | 4.74 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.17 | 4.70 |
| R4det | ppo_res_e10_s4_tf | 0.41 | 5.75 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.26 | 5.33 |
| R4det | ppo_res_e10_s5_tf | 0.35 | 5.51 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.27 | 5.42 |
| R4det | ppo_res_lstm_s3_tf | 0.94 | 7.77 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.93 | 7.79 |
| R4det | ppo_res_lstm_s4_tf | 0.90 | 7.61 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.90 | 7.75 |
| R4det | ppo_res_lstm_s5_tf | 0.97 | 7.92 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.89 | 7.71 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.40 | 5.66 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.33 | 5.37 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.21 | 4.61 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.90 | 7.74 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.86 | 7.68 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.78 | 7.16 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.23 | 4.97 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.39 | 5.68 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.42 | 5.75 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.94 | 7.78 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.91 | 7.68 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.87 | 7.56 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.23 | 4.91 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.30 | 5.69 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.28 | 5.48 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.88 | 7.73 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.88 | 7.51 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.97 | 7.91 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.37* |
| schedule_tuned | - | -0.18 |
| schedule_replay | ppo_res_e10 | -2.80* / -2.09* / -2.02* |
| schedule_replay | ppo_res_lstm | +0.02 / -0.08 / -0.21 |
| discovery | ppo_res_e10 | -2.62* / -1.90* / -1.84* |
| discovery | ppo_res_lstm | +0.20 / +0.10 / -0.02 |
| feedback_det | ppo_res_e10 | -0.23 / +0.07 / -0.23 |
| feedback_det | ppo_res_lstm | -0.01 / -0.08 / +0.36* |
| feedback_sampled | ppo_res_e10 | -0.21 / -0.35 / -0.06 |
| feedback_sampled | ppo_res_lstm | +0.06 / +0.24 / -0.20* |
| noise | ppo_res_e10 | -0.06 / +0.01 / -0.27 |
| noise | ppo_res_lstm | -0.06 / -0.17 / +0.35* |
| policy_mean | ppo_res_e10 | -2.11* / -2.40* / -3.16* |
| policy_mean | ppo_res_lstm | -0.02 / -0.09 / -0.61* |
| beyond_mean | ppo_res_e10 | -0.92* / +0.38 / +0.91* |
| beyond_mean | ppo_res_lstm | +0.03 / -0.07 / +0.76* |
| vs_bar_det | ppo_res_e10 | -2.84* / -1.83* / -2.07* |
| vs_bar_det | ppo_res_lstm | +0.19 / +0.02 / +0.33* |
| vs_bar_sampled | ppo_res_e10 | -2.88* / -2.25* / -2.17* |
| vs_bar_sampled | ppo_res_lstm | +0.21 / +0.17 / +0.13 |
| vs_best10_det | ppo_res_e10 | -3.06* / -2.05* / -2.28* |
| vs_best10_det | ppo_res_lstm | -0.02 / -0.19 / +0.12 |
| total_det | ppo_res_e10 | -1.66* / -0.65* / -0.88* |
| total_det | ppo_res_lstm | +1.38* / +1.21* / +1.52* |
| vs_schedule_det | ppo_res_e10 | -2.84* / -1.83* / -2.07* |
| vs_schedule_det | ppo_res_lstm | +0.19 / +0.02 / +0.33* |
| vs_schedule_sampled | ppo_res_e10 | -2.88* / -2.25* / -2.17* |
| vs_schedule_sampled | ppo_res_lstm | +0.21 / +0.17 / +0.13 |

## lshade_f19_d20 (GriewankRosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.02 |
| R1 | static | 0.00 | 0.56 |
| R1 | static_t1 | 0.00 | 0.52 |
| R1 | static_t2 | 0.00 | 0.59 |
| R1 | static_t3 | 0.00 | 0.58 |
| R1 | static_t4 | 0.00 | 0.60 |
| R1 | static_t5 | 0.00 | 0.51 |
| R1 | static_t6 | 0.00 | 0.59 |
| R1 | static_t7 | 0.00 | 0.52 |
| R1 | static_t8 | 0.00 | 0.55 |
| R1 | static_t9 | 0.00 | 0.53 |
| R2 | sched3 | 0.00 | 0.60 |
| R2 | sched3_t1 | 0.00 | 0.59 |
| R2 | sched3_t2 | 0.00 | 0.55 |
| R2 | sched3_t3 | 0.00 | 0.57 |
| R2 | sched3_t4 | 0.00 | 0.65 |
| R2 | sched3_t5 | 0.00 | 0.62 |
| R2 | sched3_t6 | 0.00 | 0.60 |
| R2 | sched3_t7 | 0.00 | 0.56 |
| R2 | sched3_t8 | 0.00 | 0.62 |
| R2 | sched3_t9 | 0.00 | 0.59 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.67 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.69 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.64 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.63 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.65 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.64 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.68 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.61 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.66 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.62 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.69 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.62 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.54 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.54 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.53 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.47 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.54 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.55 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.69 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.63 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.61 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.64 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.63 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.63 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.67 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.62 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.62 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.63 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.63 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.62 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.58* |
| schedule_tuned | - | +0.03 |
| schedule_replay | ppo_res_e10 | +0.13* / +0.07 / +0.05 |
| schedule_replay | ppo_res_lstm | +0.08* / +0.07* / +0.07* |
| discovery | ppo_res_e10 | +0.10* / +0.03 / +0.01 |
| discovery | ppo_res_lstm | +0.04 / +0.04 / +0.04 |
| feedback_det | ppo_res_e10 | -0.03 / +0.01 / +0.04 |
| feedback_det | ppo_res_lstm | +0.04 / +0.03 / +0.06 |
| feedback_sampled | ppo_res_e10 | +0.02 / +0.01 / +0.02 |
| feedback_sampled | ppo_res_lstm | -0.03 / -0.00 / +0.00 |
| noise | ppo_res_e10 | -0.03 / -0.00 / +0.01 |
| noise | ppo_res_lstm | -0.01 / -0.01 / -0.01 |
| policy_mean | ppo_res_e10 | -0.02 / -0.02 / -0.03 |
| policy_mean | ppo_res_lstm | -0.09* / -0.02 / -0.01 |
| beyond_mean | ppo_res_e10 | +0.13* / +0.10* / +0.12* |
| beyond_mean | ppo_res_lstm | +0.20* / +0.12* / +0.14* |
| vs_bar_det | ppo_res_e10 | +0.11* / +0.07* / +0.09* |
| vs_bar_det | ppo_res_lstm | +0.12* / +0.10* / +0.13* |
| vs_bar_sampled | ppo_res_e10 | +0.13* / +0.07 / +0.08* |
| vs_bar_sampled | ppo_res_lstm | +0.05 / +0.06 / +0.06 |
| vs_best10_det | ppo_res_e10 | +0.11* / +0.07* / +0.09* |
| vs_best10_det | ppo_res_lstm | +0.12* / +0.10* / +0.13* |
| total_det | ppo_res_e10 | +0.69* / +0.65* / +0.67* |
| total_det | ppo_res_lstm | +0.70* / +0.68* / +0.71* |
| vs_schedule_det | ppo_res_e10 | +0.07* / +0.04 / +0.05 |
| vs_schedule_det | ppo_res_lstm | +0.08* / +0.06* / +0.10* |
| vs_schedule_sampled | ppo_res_e10 | +0.09* / +0.04 / +0.04 |
| vs_schedule_sampled | ppo_res_lstm | +0.01 / +0.03 / +0.03 |

## lshade_f20_d20 (Schwefel), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.73 |
| R1 | static | 0.00 | 0.73 |
| R1 | static_t1 | 0.00 | 0.74 |
| R1 | static_t2 | 0.00 | 0.72 |
| R1 | static_t3 | 0.00 | 0.73 |
| R1 | static_t4 | 0.00 | 0.71 |
| R1 | static_t5 | 0.00 | 0.68 |
| R1 | static_t6 | 0.00 | 0.69 |
| R1 | static_t7 | 0.00 | 0.65 |
| R1 | static_t8 | 0.00 | 0.68 |
| R1 | static_t9 | 0.00 | 0.73 |
| R2 | sched3 | 0.00 | 0.73 |
| R2 | sched3_t1 | 0.00 | 0.77 |
| R2 | sched3_t2 | 0.00 | 0.72 |
| R2 | sched3_t3 | 0.00 | 0.72 |
| R2 | sched3_t4 | 0.00 | 0.80 |
| R2 | sched3_t5 | 0.00 | 0.70 |
| R2 | sched3_t6 | 0.00 | 0.68 |
| R2 | sched3_t7 | 0.00 | 0.73 |
| R2 | sched3_t8 | 0.00 | 0.68 |
| R2 | sched3_t9 | 0.00 | 0.71 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.63 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.65 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.66 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.71 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.71 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.68 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 0.71 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 0.69 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.72 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.76 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.76 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.68 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.68 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.73 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.70 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.68 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.73 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.73 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.66 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.71 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.68 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.69 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.69 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.69 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.65 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.67 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.78 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 0.71 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.68 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.69 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.01 |
| schedule_tuned | - | -0.01 |
| schedule_replay | ppo_res_e10 | -0.08* / -0.02 / -0.06* |
| schedule_replay | ppo_res_lstm | -0.05* / -0.05* / -0.05* |
| discovery | ppo_res_e10 | -0.07* / -0.01 / -0.05* |
| discovery | ppo_res_lstm | -0.04 / -0.04 / -0.04 |
| feedback_det | ppo_res_e10 | -0.03 / -0.05 / +0.03 |
| feedback_det | ppo_res_lstm | +0.02 / +0.03 / +0.07 |
| feedback_sampled | ppo_res_e10 | -0.00 / +0.04 / -0.10* |
| feedback_sampled | ppo_res_lstm | -0.02 / +0.09 / -0.01 |
| noise | ppo_res_e10 | -0.01 / -0.05 / +0.10* |
| noise | ppo_res_lstm | +0.02 / -0.01 / +0.00 |
| policy_mean | ppo_res_e10 | -0.06* / -0.01 / -0.04 |
| policy_mean | ppo_res_lstm | -0.06 / -0.01 / -0.01 |
| beyond_mean | ppo_res_e10 | -0.05* / -0.07* / +0.01 |
| beyond_mean | ppo_res_lstm | +0.03 / -0.01 / +0.03 |
| vs_bar_det | ppo_res_e10 | -0.11* / -0.08* / -0.03 |
| vs_bar_det | ppo_res_lstm | -0.03 / -0.02 / +0.02 |
| vs_bar_sampled | ppo_res_e10 | -0.09* / -0.03 / -0.06* |
| vs_bar_sampled | ppo_res_lstm | -0.05 / +0.02 / -0.06* |
| vs_best10_det | ppo_res_e10 | -0.11* / -0.08* / -0.03 |
| vs_best10_det | ppo_res_lstm | -0.03 / -0.02 / +0.02 |
| total_det | ppo_res_e10 | -0.10* / -0.07 / -0.02 |
| total_det | ppo_res_lstm | -0.02 / -0.01 / +0.03 |
| vs_schedule_det | ppo_res_e10 | -0.10* / -0.07* / -0.02 |
| vs_schedule_det | ppo_res_lstm | -0.02 / -0.01 / +0.03 |
| vs_schedule_sampled | ppo_res_e10 | -0.08* / -0.02 / -0.05 |
| vs_schedule_sampled | ppo_res_lstm | -0.03 / +0.04 / -0.04* |

## lshade_f21_d20 (Gallagher101), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.28 | 1.98 |
| R1 | static | 0.78 | 7.32 |
| R1 | static_t1 | 0.77 | 6.96 |
| R1 | static_t2 | 0.78 | 7.27 |
| R1 | static_t3 | 0.69 | 7.22 |
| R1 | static_t4 | 0.81 | 7.49 |
| R1 | static_t5 | 0.86 | 7.33 |
| R1 | static_t6 | 0.80 | 7.04 |
| R1 | static_t7 | 0.83 | 7.29 |
| R1 | static_t8 | 0.74 | 7.17 |
| R1 | static_t9 | 0.70 | 7.10 |
| R2 | sched3 | 0.83 | 7.12 |
| R2 | sched3_t1 | 0.77 | 6.96 |
| R2 | sched3_t2 | 0.91 | 7.64 |
| R2 | sched3_t3 | 0.90 | 7.24 |
| R2 | sched3_t4 | 0.83 | 7.35 |
| R2 | sched3_t5 | 0.83 | 6.87 |
| R2 | sched3_t6 | 0.80 | 7.04 |
| R2 | sched3_t7 | 0.83 | 7.29 |
| R2 | sched3_t8 | 0.77 | 7.25 |
| R2 | sched3_t9 | 0.70 | 7.10 |
| R4det | ppo_res_e10_s3_tf | 0.83 | 7.45 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.82 | 7.44 |
| R4det | ppo_res_e10_s4_tf | 0.86 | 7.47 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.88 | 7.65 |
| R4det | ppo_res_e10_s5_tf | 0.91 | 7.51 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.86 | 7.50 |
| R4det | ppo_res_lstm_s3_tf | 0.90 | 7.52 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.85 | 7.49 |
| R4det | ppo_res_lstm_s4_tf | 0.86 | 7.43 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.88 | 7.42 |
| R4det | ppo_res_lstm_s5_tf | 0.83 | 7.35 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.85 | 7.36 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.63 | 6.45 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.59 | 6.80 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.67 | 6.79 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.71 | 6.87 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.67 | 7.02 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.67 | 6.90 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.79 | 7.30 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.71 | 7.39 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.86 | 7.39 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.90 | 7.58 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.84 | 7.32 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.81 | 7.38 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.73 | 7.32 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.72 | 7.22 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.81 | 7.03 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.83 | 7.48 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.85 | 7.46 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.86 | 7.55 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +5.34* |
| schedule_tuned | - | -0.07 |
| schedule_replay | ppo_res_e10 | -0.01 / +0.07 / +0.08 |
| schedule_replay | ppo_res_lstm | +0.26* / +0.01 / +0.06 |
| discovery | ppo_res_e10 | +0.06 / +0.15 / +0.15 |
| discovery | ppo_res_lstm | +0.34 / +0.08 / +0.14 |
| feedback_det | ppo_res_e10 | +0.15 / +0.08 / +0.12 |
| feedback_det | ppo_res_lstm | -0.05 / +0.11 / -0.02 |
| feedback_sampled | ppo_res_e10 | +0.12 / +0.43* / +0.48* |
| feedback_sampled | ppo_res_lstm | +0.01 / -0.04 / -0.19 |
| noise | ppo_res_e10 | +0.02 / -0.17 / -0.37 |
| noise | ppo_res_lstm | -0.10 / +0.13 / +0.17 |
| policy_mean | ppo_res_e10 | -0.87* / -0.52* / -0.52* |
| policy_mean | ppo_res_lstm | -0.45* / -0.30* / -0.41* |
| beyond_mean | ppo_res_e10 | +1.00* / +0.68* / +0.72* |
| beyond_mean | ppo_res_lstm | +0.66* / +0.41* / +0.45* |
| vs_bar_det | ppo_res_e10 | +0.21 / +0.23 / +0.27* |
| vs_bar_det | ppo_res_lstm | +0.28 / +0.19 / +0.11 |
| vs_bar_sampled | ppo_res_e10 | +0.20 / +0.41* / +0.26 |
| vs_bar_sampled | ppo_res_lstm | +0.25 / +0.17 / +0.12 |
| vs_best10_det | ppo_res_e10 | +0.21 / +0.23 / +0.27* |
| vs_best10_det | ppo_res_lstm | +0.28 / +0.19 / +0.11 |
| total_det | ppo_res_e10 | +5.48* / +5.50* / +5.53* |
| total_det | ppo_res_lstm | +5.55* / +5.46* / +5.38* |
| vs_schedule_det | ppo_res_e10 | +0.21 / +0.23 / +0.27* |
| vs_schedule_det | ppo_res_lstm | +0.28 / +0.19 / +0.11 |
| vs_schedule_sampled | ppo_res_e10 | +0.20 / +0.41* / +0.26 |
| vs_schedule_sampled | ppo_res_lstm | +0.25 / +0.17 / +0.12 |

## lshade_f22_d20 (Gallagher21), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.52 |
| R1 | static | 0.00 | 0.19 |
| R1 | static_t1 | 0.00 | -0.54 |
| R1 | static_t2 | 0.00 | 0.12 |
| R1 | static_t3 | 0.00 | 0.18 |
| R1 | static_t4 | 0.00 | 0.24 |
| R1 | static_t5 | 0.00 | 0.10 |
| R1 | static_t6 | 0.00 | 0.13 |
| R1 | static_t7 | 0.00 | 0.15 |
| R1 | static_t8 | 0.00 | 0.15 |
| R1 | static_t9 | 0.00 | 0.08 |
| R2 | sched3 | 0.00 | 0.30 |
| R2 | sched3_t1 | 0.24 | 1.82 |
| R2 | sched3_t2 | 0.11 | 0.82 |
| R2 | sched3_t3 | 0.01 | 0.69 |
| R2 | sched3_t4 | 0.15 | 1.14 |
| R2 | sched3_t5 | 0.16 | 1.13 |
| R2 | sched3_t6 | 0.19 | 1.36 |
| R2 | sched3_t7 | 0.00 | 0.19 |
| R2 | sched3_t8 | 0.12 | 0.76 |
| R2 | sched3_t9 | 0.22 | 1.67 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 0.25 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 0.21 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 0.14 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 0.16 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 0.27 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 0.31 |
| R4det | ppo_res_lstm_s3_tf | 0.07 | 1.03 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.05 | 0.83 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 0.21 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 0.40 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 0.31 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 0.26 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 0.08 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 0.12 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 0.17 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 0.11 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 0.26 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 0.22 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 0.25 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 0.16 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 0.15 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 0.31 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 0.34 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 0.29 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 0.27 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 0.12 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 0.25 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.01 | 0.57 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 0.39 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 0.31 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.70* |
| schedule_tuned | - | +1.63* |
| schedule_replay | ppo_res_e10 | +0.06 / -0.02 / -0.04 |
| schedule_replay | ppo_res_lstm | +0.12* / +0.16* / +0.11* |
| discovery | ppo_res_e10 | -1.57* / -1.65* / -1.67* |
| discovery | ppo_res_lstm | -1.51* / -1.47* / -1.52* |
| feedback_det | ppo_res_e10 | +0.01 / -0.02 / +0.12* |
| feedback_det | ppo_res_lstm | +0.72* / -0.14* / +0.02 |
| feedback_sampled | ppo_res_e10 | -0.06 / +0.04 / +0.06 |
| feedback_sampled | ppo_res_lstm | +0.26 / +0.01 / -0.05 |
| noise | ppo_res_e10 | +0.02 / -0.04 / +0.10* |
| noise | ppo_res_lstm | +0.26* / +0.05 / +0.02 |
| policy_mean | ppo_res_e10 | -0.10 / -0.06 / -0.02 |
| policy_mean | ppo_res_lstm | -0.07 / +0.07 / +0.04 |
| beyond_mean | ppo_res_e10 | +0.17* / +0.02 / +0.10* |
| beyond_mean | ppo_res_lstm | +0.91* / -0.05 / +0.09 |
| vs_bar_det | ppo_res_e10 | -1.56* / -1.68* / -1.55* |
| vs_bar_det | ppo_res_lstm | -0.79 / -1.61* / -1.51* |
| vs_bar_sampled | ppo_res_e10 | -1.60* / -1.65* / -1.51* |
| vs_bar_sampled | ppo_res_lstm | -0.99* / -1.42* / -1.56* |
| vs_best10_det | ppo_res_e10 | -1.56* / -1.68* / -1.55* |
| vs_best10_det | ppo_res_lstm | -0.79 / -1.61* / -1.51* |
| total_det | ppo_res_e10 | +0.77* / +0.66* / +0.79* |
| total_det | ppo_res_lstm | +1.54* / +0.73* / +0.83* |
| vs_schedule_det | ppo_res_e10 | -1.56* / -1.68* / -1.55* |
| vs_schedule_det | ppo_res_lstm | -0.79 / -1.61* / -1.51* |
| vs_schedule_sampled | ppo_res_e10 | -1.60* / -1.65* / -1.51* |
| vs_schedule_sampled | ppo_res_lstm | -0.99* / -1.42* / -1.56* |

## lshade_f23_d20 (Katsuura), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.27 |
| R1 | static | 0.00 | 1.20 |
| R1 | static_t1 | 0.00 | 1.19 |
| R1 | static_t2 | 0.00 | 1.10 |
| R1 | static_t3 | 0.00 | 1.24 |
| R1 | static_t4 | 0.00 | 1.20 |
| R1 | static_t5 | 0.00 | 1.10 |
| R1 | static_t6 | 0.00 | 1.16 |
| R1 | static_t7 | 0.00 | 1.20 |
| R1 | static_t8 | 0.00 | 1.23 |
| R1 | static_t9 | 0.00 | 1.23 |
| R2 | sched3 | 0.00 | 1.53 |
| R2 | sched3_t1 | 0.00 | 1.30 |
| R2 | sched3_t2 | 0.00 | 1.82 |
| R2 | sched3_t3 | 0.00 | 1.62 |
| R2 | sched3_t4 | 0.00 | 1.68 |
| R2 | sched3_t5 | 0.00 | 1.77 |
| R2 | sched3_t6 | 0.00 | 1.75 |
| R2 | sched3_t7 | 0.00 | 1.67 |
| R2 | sched3_t8 | 0.00 | 1.79 |
| R2 | sched3_t9 | 0.00 | 1.73 |
| R4det | ppo_res_e10_s3_tf | 0.00 | 1.49 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | 1.49 |
| R4det | ppo_res_e10_s4_tf | 0.00 | 1.46 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | 1.41 |
| R4det | ppo_res_e10_s5_tf | 0.00 | 1.53 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | 1.49 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | 1.55 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | 1.52 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | 1.53 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | 1.52 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | 1.57 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | 1.49 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | 1.10 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | 1.17 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | 1.15 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | 1.19 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | 1.12 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | 1.13 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | 1.49 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | 1.52 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | 1.48 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | 1.53 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | 1.56 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | 1.55 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | 1.56 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | 1.49 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | 1.49 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | 1.51 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | 1.48 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | 1.52 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.97* |
| schedule_tuned | - | +0.58* |
| schedule_replay | ppo_res_e10 | +0.26* / +0.28* / +0.24* |
| schedule_replay | ppo_res_lstm | +0.29* / +0.32* / +0.31* |
| discovery | ppo_res_e10 | -0.33* / -0.30* / -0.34* |
| discovery | ppo_res_lstm | -0.29* / -0.26* / -0.27* |
| feedback_det | ppo_res_e10 | +0.00 / -0.06 / +0.06 |
| feedback_det | ppo_res_lstm | +0.02 / -0.03 / +0.02 |
| feedback_sampled | ppo_res_e10 | -0.07 / -0.07 / +0.00 |
| feedback_sampled | ppo_res_lstm | +0.01 / +0.03 / -0.03 |
| noise | ppo_res_e10 | +0.07 / -0.03 / +0.01 |
| noise | ppo_res_lstm | -0.01 / -0.07 / -0.03 |
| policy_mean | ppo_res_e10 | -0.13* / -0.06 / -0.09 |
| policy_mean | ppo_res_lstm | -0.04 / -0.11* / -0.10* |
| beyond_mean | ppo_res_e10 | +0.39* / +0.29* / +0.38* |
| beyond_mean | ppo_res_lstm | +0.36* / +0.41* / +0.44* |
| vs_bar_det | ppo_res_e10 | -0.32* / -0.36* / -0.28* |
| vs_bar_det | ppo_res_lstm | -0.27* / -0.29* / -0.24* |
| vs_bar_sampled | ppo_res_e10 | -0.33* / -0.40* / -0.33* |
| vs_bar_sampled | ppo_res_lstm | -0.30* / -0.30* / -0.33* |
| vs_best10_det | ppo_res_e10 | -0.18* / -0.22* / -0.14* |
| vs_best10_det | ppo_res_lstm | -0.12* / -0.15* / -0.10 |
| total_det | ppo_res_e10 | +1.23* / +1.19* / +1.27* |
| total_det | ppo_res_lstm | +1.29* / +1.26* / +1.31* |
| vs_schedule_det | ppo_res_e10 | -0.32* / -0.36* / -0.28* |
| vs_schedule_det | ppo_res_lstm | -0.27* / -0.29* / -0.24* |
| vs_schedule_sampled | ppo_res_e10 | -0.33* / -0.40* / -0.33* |
| vs_schedule_sampled | ppo_res_lstm | -0.30* / -0.30* / -0.33* |

## lshade_f24_d20 (LunacekBiRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.51 |
| R1 | static | 0.00 | -1.44 |
| R1 | static_t1 | 0.00 | -1.46 |
| R1 | static_t2 | 0.00 | -1.45 |
| R1 | static_t3 | 0.00 | -1.47 |
| R1 | static_t4 | 0.00 | -1.45 |
| R1 | static_t5 | 0.00 | -1.45 |
| R1 | static_t6 | 0.00 | -1.45 |
| R1 | static_t7 | 0.00 | -1.45 |
| R1 | static_t8 | 0.00 | -1.46 |
| R1 | static_t9 | 0.00 | -1.46 |
| R2 | sched3 | 0.00 | -1.44 |
| R2 | sched3_t1 | 0.00 | -1.45 |
| R2 | sched3_t2 | 0.00 | -1.45 |
| R2 | sched3_t3 | 0.00 | -1.46 |
| R2 | sched3_t4 | 0.00 | -1.44 |
| R2 | sched3_t5 | 0.00 | -1.45 |
| R2 | sched3_t6 | 0.00 | -1.45 |
| R2 | sched3_t7 | 0.00 | -1.45 |
| R2 | sched3_t8 | 0.00 | -1.44 |
| R2 | sched3_t9 | 0.00 | -1.44 |
| R4det | ppo_res_e10_s3_tf | 0.00 | -1.47 |
| R4sampled | ppo_res_e10_s3_tf_stoch | 0.00 | -1.47 |
| R4det | ppo_res_e10_s4_tf | 0.00 | -1.47 |
| R4sampled | ppo_res_e10_s4_tf_stoch | 0.00 | -1.46 |
| R4det | ppo_res_e10_s5_tf | 0.00 | -1.46 |
| R4sampled | ppo_res_e10_s5_tf_stoch | 0.00 | -1.46 |
| R4det | ppo_res_lstm_s3_tf | 0.00 | -1.43 |
| R4sampled | ppo_res_lstm_s3_tf_stoch | 0.00 | -1.44 |
| R4det | ppo_res_lstm_s4_tf | 0.00 | -1.44 |
| R4sampled | ppo_res_lstm_s4_tf_stoch | 0.00 | -1.44 |
| R4det | ppo_res_lstm_s5_tf | 0.00 | -1.43 |
| R4sampled | ppo_res_lstm_s5_tf_stoch | 0.00 | -1.44 |
| R1p | rpmean_ppo_res_e10_s3_tf | 0.00 | -1.83 |
| R1p | rpmean_ppo_res_e10_s4_tf | 0.00 | -1.90 |
| R1p | rpmean_ppo_res_e10_s5_tf | 0.00 | -1.91 |
| R1p | rpmean_ppo_res_lstm_s3_tf | 0.00 | -1.45 |
| R1p | rpmean_ppo_res_lstm_s4_tf | 0.00 | -1.46 |
| R1p | rpmean_ppo_res_lstm_s5_tf | 0.00 | -1.47 |
| R3a | rpmed_ppo_res_e10_s3_tf | 0.00 | -1.47 |
| R3a | rpmed_ppo_res_e10_s4_tf | 0.00 | -1.46 |
| R3a | rpmed_ppo_res_e10_s5_tf | 0.00 | -1.46 |
| R3a | rpmed_ppo_res_lstm_s3_tf | 0.00 | -1.44 |
| R3a | rpmed_ppo_res_lstm_s4_tf | 0.00 | -1.44 |
| R3a | rpmed_ppo_res_lstm_s5_tf | 0.00 | -1.44 |
| R3b | rpyoke_ppo_res_e10_s3_tf | 0.00 | -1.47 |
| R3b | rpyoke_ppo_res_e10_s4_tf | 0.00 | -1.46 |
| R3b | rpyoke_ppo_res_e10_s5_tf | 0.00 | -1.47 |
| R3b | rpyoke_ppo_res_lstm_s3_tf | 0.00 | -1.44 |
| R3b | rpyoke_ppo_res_lstm_s4_tf | 0.00 | -1.44 |
| R3b | rpyoke_ppo_res_lstm_s5_tf | 0.00 | -1.44 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.06* |
| schedule_tuned | - | +0.01 |
| schedule_replay | ppo_res_e10 | -0.02* / -0.01* / -0.02* |
| schedule_replay | ppo_res_lstm | +0.01* / +0.01 / +0.01 |
| discovery | ppo_res_e10 | -0.03* / -0.02* / -0.02* |
| discovery | ppo_res_lstm | +0.00 / +0.00 / +0.00 |
| feedback_det | ppo_res_e10 | -0.00 / -0.01* / +0.00 |
| feedback_det | ppo_res_lstm | +0.00 / +0.00 / +0.01* |
| feedback_sampled | ppo_res_e10 | +0.00 / +0.00 / +0.00 |
| feedback_sampled | ppo_res_lstm | +0.00 / -0.00 / -0.00 |
| noise | ppo_res_e10 | -0.00 / -0.00 / -0.00 |
| noise | ppo_res_lstm | -0.01 / -0.00 / -0.00 |
| policy_mean | ppo_res_e10 | -0.39* / -0.46* / -0.46* |
| policy_mean | ppo_res_lstm | -0.00 / -0.01 / -0.02* |
| beyond_mean | ppo_res_e10 | +0.36* / +0.43* / +0.44* |
| beyond_mean | ppo_res_lstm | +0.02* / +0.02* / +0.04* |
| vs_bar_det | ppo_res_e10 | -0.03* / -0.03* / -0.02* |
| vs_bar_det | ppo_res_lstm | +0.01* / +0.00 / +0.01 |
| vs_bar_sampled | ppo_res_e10 | -0.03* / -0.02* / -0.03* |
| vs_bar_sampled | ppo_res_lstm | +0.00 / -0.00 / +0.00 |
| vs_best10_det | ppo_res_e10 | -0.03* / -0.03* / -0.03* |
| vs_best10_det | ppo_res_lstm | +0.00 / +0.00 / +0.01 |
| total_det | ppo_res_e10 | +0.04* / +0.04* / +0.04* |
| total_det | ppo_res_lstm | +0.07* / +0.07* / +0.08* |
| vs_schedule_det | ppo_res_e10 | -0.03* / -0.03* / -0.02* |
| vs_schedule_det | ppo_res_lstm | +0.01* / +0.00 / +0.01 |
| vs_schedule_sampled | ppo_res_e10 | -0.03* / -0.02* / -0.03* |
| vs_schedule_sampled | ppo_res_lstm | +0.00 / -0.00 / +0.00 |

## ues13_f15_d20 (RastriginRotated), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.90 |
| R1 | static | 0.03 | 0.04 |
| R1 | static_t1 | 0.04 | -0.14 |
| R1 | static_t2 | 0.03 | -0.01 |
| R1 | static_t3 | 0.01 | -0.19 |
| R1 | static_t4 | 0.00 | 0.10 |
| R1 | static_t5 | 0.00 | -0.50 |
| R1 | static_t6 | 0.03 | -0.24 |
| R1 | static_t7 | 0.08 | 0.29 |
| R1 | static_t8 | 0.02 | -0.30 |
| R1 | static_t9 | 0.05 | -0.06 |
| R2 | sched3 | 0.34 | 2.61 |
| R2 | sched3_t1 | 0.21 | 1.45 |
| R2 | sched3_t2 | 0.14 | 1.55 |
| R2 | sched3_t3 | 0.74 | 6.01 |
| R2 | sched3_t4 | 0.23 | 1.56 |
| R2 | sched3_t5 | 0.45 | 3.50 |
| R2 | sched3_t6 | 0.20 | 1.95 |
| R2 | sched3_t7 | 0.49 | 3.80 |
| R2 | sched3_t8 | 0.18 | 1.73 |
| R2 | sched3_t9 | 0.10 | 0.48 |
| R4det | ppo_g13_s3 | 0.89 | 7.10 |
| R4sampled | ppo_g13_s3_stoch | 0.83 | 6.61 |
| R4det | ppo_g13_s4 | 0.71 | 5.62 |
| R4sampled | ppo_g13_s4_stoch | 0.67 | 5.28 |
| R4det | ppo_g13_s5 | 0.90 | 7.19 |
| R4sampled | ppo_g13_s5_stoch | 0.87 | 6.95 |
| PRin | prin_ppo_g13_s3 | 0.91 | 7.26 |
| PRin | prin_ppo_g13_s4 | 0.61 | 4.82 |
| PRin | prin_ppo_g13_s5 | 0.88 | 7.04 |
| PRinev | prinev_ppo_g13_s3 | 0.93 | 7.43 |
| PRinev | prinev_ppo_g13_s4 | 0.61 | 4.82 |
| PRinev | prinev_ppo_g13_s5 | 0.89 | 7.11 |
| PRinyk | prinyk_ppo_g13_s3 | 0.81 | 6.67 |
| PRinyk | prinyk_ppo_g13_s4 | 0.71 | 5.62 |
| PRinyk | prinyk_ppo_g13_s5 | 0.87 | 6.95 |
| PRrs | prrs_ppo_g13_s3 | 0.93 | 7.43 |
| PRrs | prrs_ppo_g13_s4 | 0.67 | 5.27 |
| PRrs | prrs_ppo_g13_s5 | 0.87 | 6.96 |
| PRrsev | prrsev_ppo_g13_s3 | 0.88 | 7.02 |
| PRrsev | prrsev_ppo_g13_s4 | 0.68 | 5.36 |
| PRrsev | prrsev_ppo_g13_s5 | 0.85 | 6.78 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.83 | 6.65 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.56 | 4.38 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.88 | 7.03 |
| R3ev | rpev_ppo_g13_s3 | 0.87 | 6.95 |
| R3ev | rpev_ppo_g13_s4 | 0.56 | 4.41 |
| R3ev | rpev_ppo_g13_s5 | 0.85 | 6.77 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -0.82 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.07 |
| R1p | rpmean_ppo_g13_s5 | 0.05 | 0.05 |
| R3a | rpmed_ppo_g13_s3 | 0.88 | 7.01 |
| R3a | rpmed_ppo_g13_s4 | 0.58 | 4.55 |
| R3a | rpmed_ppo_g13_s5 | 0.94 | 7.51 |
| R3b | rpyoke_ppo_g13_s3 | 0.85 | 6.78 |
| R3b | rpyoke_ppo_g13_s4 | 0.64 | 5.13 |
| R3b | rpyoke_ppo_g13_s5 | 0.83 | 6.61 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.00* |
| schedule_tuned | - | +5.91* |
| schedule_replay | ppo_g13 | +6.91* / +4.44* / +7.41* |
| discovery | ppo_g13 | +1.00* / -1.46* / +1.50* |
| feedback_det | ppo_g13 | +0.09 / +1.07* / -0.33 |
| feedback_sampled | ppo_g13 | -0.17 / +0.14 / +0.34 |
| noise | ppo_g13 | -0.24 / +0.59 / -0.90* |
| policy_mean | ppo_g13 | -0.93* / -1.18* / -0.05 |
| beyond_mean | ppo_g13 | +7.93* / +6.69* / +7.14* |
| vs_bar_det | ppo_g13 | +1.09* / -0.39 / +1.18* |
| vs_bar_sampled | ppo_g13 | +0.60 / -0.73 / +0.94* |
| vs_best10_det | ppo_g13 | +1.09* / -0.39 / +1.18* |
| total_det | ppo_g13 | +8.00* / +6.52* / +8.09* |
| partial_in_det | ppo_g13 | -0.16 / +0.80 / +0.15 |
| partial_rs_det | ppo_g13 | -0.33 / +0.35 / +0.23 |
| partial_in_sampled | ppo_g13 | -0.06 / -0.34 / -0.01 |
| partial_rs_sampled | ppo_g13 | -0.04 / +0.89 / -0.08 |
| vs_schedule_det | ppo_g13 | +1.09* / -0.39 / +1.18* |
| vs_schedule_sampled | ppo_g13 | +0.60 / -0.73 / +0.94* |
| event_clock | ppo_g13 | -0.06 / -0.14 / -0.74* |
| feedback_event_det | ppo_g13 | +0.15 / +1.21* / +0.41 |
| partial_in_event_det | ppo_g13 | -0.33 / +0.80 / +0.08 |
| partial_rs_event_det | ppo_g13 | +0.09 / +0.26 / +0.41 |

## ues13_f16_d20 (Weierstrass), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.54 |
| R1 | static | 0.36 | 4.13 |
| R1 | static_t1 | 0.41 | 4.48 |
| R1 | static_t2 | 0.31 | 3.40 |
| R1 | static_t3 | 0.55 | 5.72 |
| R1 | static_t4 | 0.51 | 5.54 |
| R1 | static_t5 | 0.27 | 4.06 |
| R1 | static_t6 | 0.35 | 4.47 |
| R1 | static_t7 | 0.44 | 4.48 |
| R1 | static_t8 | 0.54 | 5.20 |
| R1 | static_t9 | 0.43 | 4.97 |
| R2 | sched3 | 0.59 | 5.46 |
| R2 | sched3_t1 | 0.39 | 4.62 |
| R2 | sched3_t2 | 0.48 | 5.02 |
| R2 | sched3_t3 | 0.55 | 5.45 |
| R2 | sched3_t4 | 0.51 | 5.54 |
| R2 | sched3_t5 | 0.66 | 6.17 |
| R2 | sched3_t6 | 0.40 | 4.59 |
| R2 | sched3_t7 | 0.64 | 6.34 |
| R2 | sched3_t8 | 0.51 | 5.24 |
| R2 | sched3_t9 | 0.55 | 5.52 |
| R4det | ppo_g13_s3 | 0.63 | 5.89 |
| R4sampled | ppo_g13_s3_stoch | 0.62 | 5.74 |
| R4det | ppo_g13_s4 | 0.68 | 6.31 |
| R4sampled | ppo_g13_s4_stoch | 0.69 | 6.40 |
| R4det | ppo_g13_s5 | 0.73 | 6.56 |
| R4sampled | ppo_g13_s5_stoch | 0.73 | 6.51 |
| PRin | prin_ppo_g13_s3 | 0.52 | 5.06 |
| PRin | prin_ppo_g13_s4 | 0.65 | 5.96 |
| PRin | prin_ppo_g13_s5 | 0.63 | 6.00 |
| PRinev | prinev_ppo_g13_s3 | 0.59 | 5.70 |
| PRinev | prinev_ppo_g13_s4 | 0.68 | 6.25 |
| PRinev | prinev_ppo_g13_s5 | 0.70 | 6.40 |
| PRinyk | prinyk_ppo_g13_s3 | 0.51 | 5.25 |
| PRinyk | prinyk_ppo_g13_s4 | 0.65 | 6.13 |
| PRinyk | prinyk_ppo_g13_s5 | 0.56 | 5.59 |
| PRrs | prrs_ppo_g13_s3 | 0.47 | 4.70 |
| PRrs | prrs_ppo_g13_s4 | 0.64 | 5.96 |
| PRrs | prrs_ppo_g13_s5 | 0.32 | 3.60 |
| PRrsev | prrsev_ppo_g13_s3 | 0.60 | 5.79 |
| PRrsev | prrsev_ppo_g13_s4 | 0.63 | 6.01 |
| PRrsev | prrsev_ppo_g13_s5 | 0.70 | 6.34 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.49 | 4.97 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.70 | 6.40 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.47 | 4.76 |
| R3ev | rpev_ppo_g13_s3 | 0.61 | 5.85 |
| R3ev | rpev_ppo_g13_s4 | 0.56 | 5.67 |
| R3ev | rpev_ppo_g13_s5 | 0.72 | 6.59 |
| R1p | rpmean_ppo_g13_s3 | 0.03 | 2.38 |
| R1p | rpmean_ppo_g13_s4 | 0.14 | 3.24 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | 0.59 |
| R3a | rpmed_ppo_g13_s3 | 0.37 | 4.15 |
| R3a | rpmed_ppo_g13_s4 | 0.50 | 5.20 |
| R3a | rpmed_ppo_g13_s5 | 0.33 | 3.45 |
| R3b | rpyoke_ppo_g13_s3 | 0.50 | 5.12 |
| R3b | rpyoke_ppo_g13_s4 | 0.61 | 5.90 |
| R3b | rpyoke_ppo_g13_s5 | 0.48 | 5.02 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +5.00* |
| schedule_tuned | - | +0.63 |
| schedule_replay | ppo_g13 | -1.39* / -0.34 / -2.09* |
| discovery | ppo_g13 | -2.02* / -0.97* / -2.72* |
| feedback_det | ppo_g13 | +1.74* / +1.11* / +3.11* |
| feedback_sampled | ppo_g13 | +0.63 / +0.50 / +1.49* |
| noise | ppo_g13 | +0.96* / +0.70* / +1.57* |
| policy_mean | ppo_g13 | -3.16* / -2.30* / -4.95* |
| beyond_mean | ppo_g13 | +3.51* / +3.07* / +5.97* |
| vs_bar_det | ppo_g13 | -0.28 / +0.14 / +0.39 |
| vs_bar_sampled | ppo_g13 | -0.43 / +0.23 / +0.33 |
| vs_best10_det | ppo_g13 | -0.45 / -0.03 / +0.22 |
| total_det | ppo_g13 | +5.35* / +5.77* / +6.02* |
| partial_in_det | ppo_g13 | +0.83* / +0.35 / +0.57 |
| partial_rs_det | ppo_g13 | +1.19* / +0.35 / +2.97* |
| partial_in_sampled | ppo_g13 | +0.49 / +0.27 / +0.92* |
| partial_rs_sampled | ppo_g13 | +0.77* / -0.00 / +1.75* |
| vs_schedule_det | ppo_g13 | -0.28 / +0.14 / +0.39 |
| vs_schedule_sampled | ppo_g13 | -0.43 / +0.23 / +0.33 |
| event_clock | ppo_g13 | +1.69* / +0.47 / +3.14* |
| feedback_event_det | ppo_g13 | +0.05 / +0.64* / -0.02 |
| partial_in_event_det | ppo_g13 | +0.19 / +0.06 / +0.16 |
| partial_rs_event_det | ppo_g13 | +0.11 / +0.31 / +0.23 |

## ues13_f17_d20 (Schaffers10), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.96 |
| R1 | static | 0.66 | 7.51 |
| R1 | static_t1 | 0.39 | 7.02 |
| R1 | static_t2 | 0.79 | 7.76 |
| R1 | static_t3 | 0.64 | 7.39 |
| R1 | static_t4 | 0.62 | 7.63 |
| R1 | static_t5 | 0.61 | 7.51 |
| R1 | static_t6 | 0.28 | 6.40 |
| R1 | static_t7 | 0.45 | 7.26 |
| R1 | static_t8 | 0.24 | 6.74 |
| R1 | static_t9 | 0.87 | 7.88 |
| R2 | sched3 | 0.94 | 7.88 |
| R2 | sched3_t1 | 0.93 | 7.77 |
| R2 | sched3_t2 | 0.84 | 7.78 |
| R2 | sched3_t3 | 0.78 | 7.69 |
| R2 | sched3_t4 | 0.79 | 7.73 |
| R2 | sched3_t5 | 0.75 | 7.69 |
| R2 | sched3_t6 | 0.93 | 7.92 |
| R2 | sched3_t7 | 0.90 | 7.88 |
| R2 | sched3_t8 | 0.85 | 7.80 |
| R2 | sched3_t9 | 0.85 | 7.84 |
| R4det | ppo_g13_s3 | 0.88 | 7.85 |
| R4sampled | ppo_g13_s3_stoch | 0.89 | 7.89 |
| R4det | ppo_g13_s4 | 0.91 | 7.93 |
| R4sampled | ppo_g13_s4_stoch | 0.94 | 7.93 |
| R4det | ppo_g13_s5 | 0.90 | 7.90 |
| R4sampled | ppo_g13_s5_stoch | 0.90 | 7.87 |
| PRin | prin_ppo_g13_s3 | 0.92 | 7.91 |
| PRin | prin_ppo_g13_s4 | 0.95 | 7.95 |
| PRin | prin_ppo_g13_s5 | 0.94 | 7.94 |
| PRinev | prinev_ppo_g13_s3 | 0.91 | 7.91 |
| PRinev | prinev_ppo_g13_s4 | 0.94 | 7.94 |
| PRinev | prinev_ppo_g13_s5 | 0.90 | 7.89 |
| PRinyk | prinyk_ppo_g13_s3 | 0.87 | 7.79 |
| PRinyk | prinyk_ppo_g13_s4 | 0.97 | 7.97 |
| PRinyk | prinyk_ppo_g13_s5 | 0.88 | 7.88 |
| PRrs | prrs_ppo_g13_s3 | 0.87 | 7.85 |
| PRrs | prrs_ppo_g13_s4 | 0.90 | 7.89 |
| PRrs | prrs_ppo_g13_s5 | 0.75 | 7.67 |
| PRrsev | prrsev_ppo_g13_s3 | 0.91 | 7.88 |
| PRrsev | prrsev_ppo_g13_s4 | 0.90 | 7.93 |
| PRrsev | prrsev_ppo_g13_s5 | 0.95 | 7.95 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.91 | 7.88 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.90 | 7.89 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.79 | 7.72 |
| R3ev | rpev_ppo_g13_s3 | 0.93 | 7.88 |
| R3ev | rpev_ppo_g13_s4 | 0.95 | 7.94 |
| R3ev | rpev_ppo_g13_s5 | 0.91 | 7.89 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | 1.22 |
| R1p | rpmean_ppo_g13_s4 | 0.07 | 6.08 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | 2.00 |
| R3a | rpmed_ppo_g13_s3 | 0.91 | 7.84 |
| R3a | rpmed_ppo_g13_s4 | 0.95 | 7.96 |
| R3a | rpmed_ppo_g13_s5 | 0.81 | 7.66 |
| R3b | rpyoke_ppo_g13_s3 | 0.89 | 7.87 |
| R3b | rpyoke_ppo_g13_s4 | 0.92 | 7.91 |
| R3b | rpyoke_ppo_g13_s5 | 0.81 | 7.71 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +6.81* |
| schedule_tuned | - | +0.12 |
| schedule_replay | ppo_g13 | +0.08 / +0.20* / -0.10 |
| discovery | ppo_g13 | -0.04 / +0.08 / -0.22* |
| feedback_det | ppo_g13 | +0.01 / -0.03 / +0.24* |
| feedback_sampled | ppo_g13 | +0.02 / +0.02 / +0.15 |
| noise | ppo_g13 | +0.02 / -0.05 / +0.05 |
| policy_mean | ppo_g13 | -6.54* / -1.68* / -5.76* |
| beyond_mean | ppo_g13 | +6.63* / +1.85* / +5.91* |
| vs_bar_det | ppo_g13 | -0.02 / +0.05 / +0.03 |
| vs_bar_sampled | ppo_g13 | +0.01 / +0.06 / -0.01 |
| vs_best10_det | ppo_g13 | -0.03 / +0.05 / +0.02 |
| total_det | ppo_g13 | +6.90* / +6.98* / +6.95* |
| partial_in_det | ppo_g13 | -0.05 / -0.01 / -0.03 |
| partial_rs_det | ppo_g13 | +0.00 / +0.04 / +0.24* |
| partial_in_sampled | ppo_g13 | +0.10 / -0.04 / -0.01 |
| partial_rs_sampled | ppo_g13 | +0.01 / +0.04 / +0.15* |
| vs_schedule_det | ppo_g13 | -0.02 / +0.05 / +0.03 |
| vs_schedule_sampled | ppo_g13 | +0.01 / +0.06 / -0.01 |
| event_clock | ppo_g13 | +0.04 / -0.02 / +0.23* |
| feedback_event_det | ppo_g13 | -0.02 / -0.01 / +0.01 |
| partial_in_event_det | ppo_g13 | -0.05 / -0.01 / +0.02 |
| partial_rs_event_det | ppo_g13 | -0.02 / +0.00 / -0.05 |

## ues13_f18_d20 (Schaffers1000), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 0.21 |
| R1 | static | 0.13 | 5.87 |
| R1 | static_t1 | 0.33 | 6.37 |
| R1 | static_t2 | 0.19 | 5.92 |
| R1 | static_t3 | 0.60 | 7.30 |
| R1 | static_t4 | 0.63 | 7.44 |
| R1 | static_t5 | 0.58 | 7.30 |
| R1 | static_t6 | 0.00 | 5.72 |
| R1 | static_t7 | 0.48 | 6.75 |
| R1 | static_t8 | 0.18 | 6.10 |
| R1 | static_t9 | 0.40 | 6.13 |
| R2 | sched3 | 0.87 | 7.82 |
| R2 | sched3_t1 | 0.84 | 7.76 |
| R2 | sched3_t2 | 0.82 | 7.70 |
| R2 | sched3_t3 | 0.85 | 7.79 |
| R2 | sched3_t4 | 0.80 | 7.71 |
| R2 | sched3_t5 | 0.86 | 7.70 |
| R2 | sched3_t6 | 0.85 | 7.72 |
| R2 | sched3_t7 | 0.84 | 7.79 |
| R2 | sched3_t8 | 0.83 | 7.68 |
| R2 | sched3_t9 | 0.93 | 7.86 |
| R4det | ppo_g13_s3 | 0.90 | 7.88 |
| R4sampled | ppo_g13_s3_stoch | 0.88 | 7.85 |
| R4det | ppo_g13_s4 | 0.88 | 7.82 |
| R4sampled | ppo_g13_s4_stoch | 0.92 | 7.90 |
| R4det | ppo_g13_s5 | 0.92 | 7.88 |
| R4sampled | ppo_g13_s5_stoch | 0.92 | 7.91 |
| PRin | prin_ppo_g13_s3 | 0.92 | 7.89 |
| PRin | prin_ppo_g13_s4 | 0.91 | 7.85 |
| PRin | prin_ppo_g13_s5 | 0.88 | 7.85 |
| PRinev | prinev_ppo_g13_s3 | 0.89 | 7.84 |
| PRinev | prinev_ppo_g13_s4 | 0.86 | 7.77 |
| PRinev | prinev_ppo_g13_s5 | 0.90 | 7.87 |
| PRinyk | prinyk_ppo_g13_s3 | 0.87 | 7.83 |
| PRinyk | prinyk_ppo_g13_s4 | 0.84 | 7.80 |
| PRinyk | prinyk_ppo_g13_s5 | 0.95 | 7.92 |
| PRrs | prrs_ppo_g13_s3 | 0.76 | 7.64 |
| PRrs | prrs_ppo_g13_s4 | 0.79 | 7.74 |
| PRrs | prrs_ppo_g13_s5 | 0.86 | 7.77 |
| PRrsev | prrsev_ppo_g13_s3 | 0.91 | 7.88 |
| PRrsev | prrsev_ppo_g13_s4 | 0.90 | 7.86 |
| PRrsev | prrsev_ppo_g13_s5 | 0.87 | 7.83 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.84 | 7.74 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.83 | 7.76 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.84 | 7.73 |
| R3ev | rpev_ppo_g13_s3 | 0.88 | 7.85 |
| R3ev | rpev_ppo_g13_s4 | 0.91 | 7.88 |
| R3ev | rpev_ppo_g13_s5 | 0.89 | 7.85 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | 0.56 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -0.13 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | 0.61 |
| R3a | rpmed_ppo_g13_s3 | 0.83 | 7.72 |
| R3a | rpmed_ppo_g13_s4 | 0.84 | 7.73 |
| R3a | rpmed_ppo_g13_s5 | 0.90 | 7.88 |
| R3b | rpyoke_ppo_g13_s3 | 0.78 | 7.70 |
| R3b | rpyoke_ppo_g13_s4 | 0.85 | 7.74 |
| R3b | rpyoke_ppo_g13_s5 | 0.92 | 7.88 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +7.09* |
| schedule_tuned | - | +0.49* |
| schedule_replay | ppo_g13 | +0.42* / +0.43* / +0.57* |
| discovery | ppo_g13 | -0.07 / -0.06 / +0.09 |
| feedback_det | ppo_g13 | +0.15* / +0.08 / +0.00 |
| feedback_sampled | ppo_g13 | +0.15* / +0.16 / +0.03 |
| noise | ppo_g13 | -0.02 / +0.01 / +0.00 |
| policy_mean | ppo_g13 | -6.74* / -7.43* / -6.69* |
| beyond_mean | ppo_g13 | +7.31* / +7.95* / +7.26* |
| vs_bar_det | ppo_g13 | +0.09 / +0.03 / +0.09 |
| vs_bar_sampled | ppo_g13 | +0.06 / +0.11 / +0.12* |
| vs_best10_det | ppo_g13 | +0.09 / +0.03 / +0.09 |
| total_det | ppo_g13 | +7.66* / +7.61* / +7.67* |
| partial_in_det | ppo_g13 | -0.02 / -0.03 / +0.03 |
| partial_rs_det | ppo_g13 | +0.23* / +0.08 / +0.11 |
| partial_in_sampled | ppo_g13 | +0.03 / +0.10 / -0.01 |
| partial_rs_sampled | ppo_g13 | +0.12 / +0.13* / +0.18* |
| vs_schedule_det | ppo_g13 | +0.09 / +0.03 / +0.09 |
| vs_schedule_sampled | ppo_g13 | +0.06 / +0.11 / +0.12* |
| event_clock | ppo_g13 | +0.13 / +0.14* / -0.02 |
| feedback_event_det | ppo_g13 | +0.03 / -0.06 / +0.03 |
| partial_in_event_det | ppo_g13 | +0.03 / +0.04 / +0.01 |
| partial_rs_event_det | ppo_g13 | -0.01 / -0.04 / +0.05 |

## ues13_f19_d20 (GriewankRosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 1.18 |
| R1 | static | 0.00 | 1.37 |
| R1 | static_t1 | 0.00 | 1.28 |
| R1 | static_t2 | 0.00 | 1.33 |
| R1 | static_t3 | 0.00 | 1.34 |
| R1 | static_t4 | 0.00 | 1.43 |
| R1 | static_t5 | 0.00 | 1.34 |
| R1 | static_t6 | 0.00 | 1.35 |
| R1 | static_t7 | 0.00 | 1.43 |
| R1 | static_t8 | 0.00 | 1.38 |
| R1 | static_t9 | 0.00 | 1.37 |
| R2 | sched3 | 0.00 | 1.40 |
| R2 | sched3_t1 | 0.00 | 1.38 |
| R2 | sched3_t2 | 0.00 | 1.43 |
| R2 | sched3_t3 | 0.00 | 1.38 |
| R2 | sched3_t4 | 0.00 | 1.44 |
| R2 | sched3_t5 | 0.00 | 1.37 |
| R2 | sched3_t6 | 0.00 | 1.35 |
| R2 | sched3_t7 | 0.00 | 1.44 |
| R2 | sched3_t8 | 0.00 | 1.42 |
| R2 | sched3_t9 | 0.00 | 1.38 |
| R4det | ppo_g13_s3 | 0.00 | 1.46 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | 1.45 |
| R4det | ppo_g13_s4 | 0.00 | 1.55 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | 1.54 |
| R4det | ppo_g13_s5 | 0.00 | 1.46 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | 1.41 |
| PRin | prin_ppo_g13_s3 | 0.00 | 1.47 |
| PRin | prin_ppo_g13_s4 | 0.00 | 1.50 |
| PRin | prin_ppo_g13_s5 | 0.00 | 1.43 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | 1.49 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | 1.55 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | 1.48 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | 1.48 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | 1.56 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | 1.47 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | 1.49 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | 1.43 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | 1.44 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | 1.47 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | 1.53 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | 1.44 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | 1.47 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | 1.46 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | 1.44 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | 1.49 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | 1.56 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | 1.48 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | 1.39 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | 0.83 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | 1.29 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | 1.48 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | 1.46 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | 1.49 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | 1.46 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | 1.47 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | 1.46 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.25* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g13 | +0.05* / +0.03 / +0.07* |
| discovery | ppo_g13 | +0.05* / +0.03 / +0.06* |
| feedback_det | ppo_g13 | -0.02 / +0.09* / -0.03 |
| feedback_sampled | ppo_g13 | -0.01 / +0.07* / -0.05 |
| noise | ppo_g13 | -0.02 / +0.01 / -0.03 |
| policy_mean | ppo_g13 | -0.04 / -0.60* / -0.14* |
| beyond_mean | ppo_g13 | +0.07* / +0.72* / +0.17* |
| vs_bar_det | ppo_g13 | +0.03 / +0.12* / +0.03 |
| vs_bar_sampled | ppo_g13 | +0.02 / +0.11* / -0.02 |
| vs_best10_det | ppo_g13 | +0.02 / +0.11* / +0.02 |
| total_det | ppo_g13 | +0.28* / +0.37* / +0.28* |
| partial_in_det | ppo_g13 | -0.01 / +0.04 / +0.03 |
| partial_rs_det | ppo_g13 | -0.03 / +0.11* / +0.02 |
| partial_in_sampled | ppo_g13 | -0.03 / -0.02 / -0.06* |
| partial_rs_sampled | ppo_g13 | -0.03 / +0.08* / -0.03 |
| vs_schedule_det | ppo_g13 | +0.03 / +0.12* / +0.03 |
| vs_schedule_sampled | ppo_g13 | +0.02 / +0.11* / -0.02 |
| event_clock | ppo_g13 | +0.01 / +0.10* / -0.01 |
| feedback_event_det | ppo_g13 | -0.03 / -0.01 / -0.02 |
| partial_in_event_det | ppo_g13 | -0.03 / -0.01 / -0.02 |
| partial_rs_event_det | ppo_g13 | -0.01 / +0.01 / +0.02 |

## ues13_f20_d20 (Schwefel), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.16 |
| R1 | static | 0.00 | -0.04 |
| R1 | static_t1 | 0.00 | -0.06 |
| R1 | static_t2 | 0.00 | -0.03 |
| R1 | static_t3 | 0.00 | 0.01 |
| R1 | static_t4 | 0.00 | -0.06 |
| R1 | static_t5 | 0.00 | -0.02 |
| R1 | static_t6 | 0.00 | -0.03 |
| R1 | static_t7 | 0.00 | 0.02 |
| R1 | static_t8 | 0.00 | -0.05 |
| R1 | static_t9 | 0.00 | -0.00 |
| R2 | sched3 | 0.00 | 0.07 |
| R2 | sched3_t1 | 0.00 | 0.03 |
| R2 | sched3_t2 | 0.00 | -0.02 |
| R2 | sched3_t3 | 0.00 | 0.08 |
| R2 | sched3_t4 | 0.00 | 0.04 |
| R2 | sched3_t5 | 0.00 | 0.09 |
| R2 | sched3_t6 | 0.00 | 0.04 |
| R2 | sched3_t7 | 0.00 | 0.12 |
| R2 | sched3_t8 | 0.00 | 0.06 |
| R2 | sched3_t9 | 0.00 | 0.02 |
| R4det | ppo_g13_s3 | 0.00 | 0.17 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | 0.17 |
| R4det | ppo_g13_s4 | 0.00 | 0.23 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | 0.21 |
| R4det | ppo_g13_s5 | 0.00 | 0.19 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | 0.20 |
| PRin | prin_ppo_g13_s3 | 0.00 | 0.20 |
| PRin | prin_ppo_g13_s4 | 0.00 | 0.20 |
| PRin | prin_ppo_g13_s5 | 0.00 | 0.20 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | 0.19 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | 0.20 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | 0.20 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | 0.18 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | 0.20 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | 0.18 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | 0.16 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | 0.24 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | 0.19 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | 0.15 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | 0.26 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | 0.20 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | 0.20 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | 0.21 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | 0.17 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | 0.16 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | 0.24 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | 0.20 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -0.04 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -0.03 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | 0.00 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | 0.17 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | 0.24 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | 0.21 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | 0.17 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | 0.20 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | 0.18 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.17* |
| schedule_tuned | - | +0.09* |
| schedule_replay | ppo_g13 | +0.16* / +0.24* / +0.20* |
| discovery | ppo_g13 | +0.08* / +0.15* / +0.11* |
| feedback_det | ppo_g13 | +0.00 / -0.02 / -0.02 |
| feedback_sampled | ppo_g13 | -0.01 / +0.01 / +0.03* |
| noise | ppo_g13 | +0.00 / -0.04* / -0.03* |
| policy_mean | ppo_g13 | -0.05* / -0.04* / -0.00 |
| beyond_mean | ppo_g13 | +0.21* / +0.26* / +0.19* |
| vs_bar_det | ppo_g13 | +0.08* / +0.13* / +0.10* |
| vs_bar_sampled | ppo_g13 | +0.07* / +0.12* / +0.11* |
| vs_best10_det | ppo_g13 | +0.05* / +0.10* / +0.07* |
| total_det | ppo_g13 | +0.33* / +0.39* / +0.35* |
| partial_in_det | ppo_g13 | -0.03* / +0.02 / -0.01 |
| partial_rs_det | ppo_g13 | +0.01 / -0.01 / +0.00 |
| partial_in_sampled | ppo_g13 | -0.01 / +0.01 / +0.03* |
| partial_rs_sampled | ppo_g13 | -0.03* / -0.00 / +0.03* |
| vs_schedule_det | ppo_g13 | +0.08* / +0.13* / +0.10* |
| vs_schedule_sampled | ppo_g13 | +0.07* / +0.12* / +0.11* |
| event_clock | ppo_g13 | -0.01 / +0.00 / -0.01 |
| feedback_event_det | ppo_g13 | +0.01 / -0.02 / -0.01 |
| partial_in_event_det | ppo_g13 | -0.02 / +0.02 / -0.01 |
| partial_rs_event_det | ppo_g13 | +0.02 / -0.03* / -0.01 |

## ues13_f21_d20 (Gallagher101), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.41 | 3.05 |
| R1 | static | 0.68 | 5.45 |
| R1 | static_t1 | 0.43 | 3.28 |
| R1 | static_t2 | 0.42 | 3.37 |
| R1 | static_t3 | 0.43 | 3.34 |
| R1 | static_t4 | 0.50 | 3.90 |
| R1 | static_t5 | 0.49 | 3.81 |
| R1 | static_t6 | 0.51 | 4.05 |
| R1 | static_t7 | 0.42 | 3.66 |
| R1 | static_t8 | 0.45 | 3.45 |
| R1 | static_t9 | 0.47 | 3.65 |
| R2 | sched3 | 0.69 | 5.67 |
| R2 | sched3_t1 | 0.64 | 5.10 |
| R2 | sched3_t2 | 0.67 | 5.33 |
| R2 | sched3_t3 | 0.63 | 5.02 |
| R2 | sched3_t4 | 0.50 | 3.90 |
| R2 | sched3_t5 | 0.72 | 5.75 |
| R2 | sched3_t6 | 0.51 | 4.04 |
| R2 | sched3_t7 | 0.66 | 5.27 |
| R2 | sched3_t8 | 0.58 | 4.61 |
| R2 | sched3_t9 | 0.56 | 4.60 |
| R4det | ppo_g13_s3 | 0.67 | 5.33 |
| R4sampled | ppo_g13_s3_stoch | 0.56 | 4.53 |
| R4det | ppo_g13_s4 | 0.47 | 3.67 |
| R4sampled | ppo_g13_s4_stoch | 0.45 | 3.50 |
| R4det | ppo_g13_s5 | 0.51 | 4.16 |
| R4sampled | ppo_g13_s5_stoch | 0.47 | 3.89 |
| PRin | prin_ppo_g13_s3 | 0.59 | 4.70 |
| PRin | prin_ppo_g13_s4 | 0.46 | 3.56 |
| PRin | prin_ppo_g13_s5 | 0.47 | 3.81 |
| PRinev | prinev_ppo_g13_s3 | 0.60 | 4.77 |
| PRinev | prinev_ppo_g13_s4 | 0.44 | 3.40 |
| PRinev | prinev_ppo_g13_s5 | 0.48 | 3.87 |
| PRinyk | prinyk_ppo_g13_s3 | 0.65 | 5.25 |
| PRinyk | prinyk_ppo_g13_s4 | 0.41 | 3.17 |
| PRinyk | prinyk_ppo_g13_s5 | 0.48 | 3.77 |
| PRrs | prrs_ppo_g13_s3 | 0.59 | 4.98 |
| PRrs | prrs_ppo_g13_s4 | 0.43 | 3.40 |
| PRrs | prrs_ppo_g13_s5 | 0.45 | 3.65 |
| PRrsev | prrsev_ppo_g13_s3 | 0.57 | 4.75 |
| PRrsev | prrsev_ppo_g13_s4 | 0.47 | 3.68 |
| PRrsev | prrsev_ppo_g13_s5 | 0.49 | 3.94 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.58 | 4.77 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.45 | 3.58 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.43 | 3.60 |
| R3ev | rpev_ppo_g13_s3 | 0.58 | 4.94 |
| R3ev | rpev_ppo_g13_s4 | 0.46 | 3.67 |
| R3ev | rpev_ppo_g13_s5 | 0.45 | 3.54 |
| R1p | rpmean_ppo_g13_s3 | 0.41 | 3.11 |
| R1p | rpmean_ppo_g13_s4 | 0.41 | 3.05 |
| R1p | rpmean_ppo_g13_s5 | 0.41 | 3.05 |
| R3a | rpmed_ppo_g13_s3 | 0.56 | 4.58 |
| R3a | rpmed_ppo_g13_s4 | 0.42 | 3.24 |
| R3a | rpmed_ppo_g13_s5 | 0.45 | 3.55 |
| R3b | rpyoke_ppo_g13_s3 | 0.56 | 4.60 |
| R3b | rpyoke_ppo_g13_s4 | 0.45 | 3.57 |
| R3b | rpyoke_ppo_g13_s5 | 0.44 | 3.48 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.40* |
| schedule_tuned | - | +0.22 |
| schedule_replay | ppo_g13 | -0.86* / -2.20* / -1.90* |
| discovery | ppo_g13 | -1.08* / -2.42* / -2.12* |
| feedback_det | ppo_g13 | +0.74 / +0.43* / +0.61 |
| feedback_sampled | ppo_g13 | -0.07 / -0.07 / +0.41 |
| noise | ppo_g13 | +0.02 / +0.33* / -0.07 |
| policy_mean | ppo_g13 | -2.34* / -2.39* / -2.40* |
| beyond_mean | ppo_g13 | +2.22* / +0.62* / +1.11* |
| vs_bar_det | ppo_g13 | -0.34 / -2.00* / -1.51* |
| vs_bar_sampled | ppo_g13 | -1.14* / -2.17* / -1.78* |
| vs_best10_det | ppo_g13 | -0.34 / -2.00* / -1.51* |
| total_det | ppo_g13 | +2.28* / +0.63* / +1.11* |
| partial_in_det | ppo_g13 | +0.63 / +0.11 / +0.34 |
| partial_rs_det | ppo_g13 | +0.35 / +0.27 / +0.50 |
| partial_in_sampled | ppo_g13 | -0.72 / +0.34* / +0.13 |
| partial_rs_sampled | ppo_g13 | -0.24 / -0.08 / +0.29 |
| vs_schedule_det | ppo_g13 | -0.34 / -2.00* / -1.51* |
| vs_schedule_sampled | ppo_g13 | -1.14* / -2.17* / -1.78* |
| event_clock | ppo_g13 | +0.36 / +0.43* / -0.01 |
| feedback_event_det | ppo_g13 | +0.39 / +0.00 / +0.62* |
| partial_in_event_det | ppo_g13 | +0.56 / +0.27 / +0.29 |
| partial_rs_event_det | ppo_g13 | +0.58 / -0.00 / +0.22 |

## ues13_f22_d20 (Gallagher21), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.09 | 0.31 |
| R1 | static | 0.10 | 0.39 |
| R1 | static_t1 | 0.06 | 0.45 |
| R1 | static_t2 | 0.06 | 0.47 |
| R1 | static_t3 | 0.07 | 0.47 |
| R1 | static_t4 | 0.09 | 0.36 |
| R1 | static_t5 | 0.09 | 0.31 |
| R1 | static_t6 | 0.09 | 0.33 |
| R1 | static_t7 | 0.09 | 0.32 |
| R1 | static_t8 | 0.06 | 0.54 |
| R1 | static_t9 | 0.09 | 0.52 |
| R2 | sched3 | 0.10 | 0.39 |
| R2 | sched3_t1 | 0.09 | 0.53 |
| R2 | sched3_t2 | 0.06 | 0.47 |
| R2 | sched3_t3 | 0.08 | 0.48 |
| R2 | sched3_t4 | 0.09 | 0.47 |
| R2 | sched3_t5 | 0.09 | 0.34 |
| R2 | sched3_t6 | 0.09 | 0.37 |
| R2 | sched3_t7 | 0.09 | 0.51 |
| R2 | sched3_t8 | 0.08 | 0.60 |
| R2 | sched3_t9 | 0.09 | 0.52 |
| R4det | ppo_g13_s3 | 0.09 | 0.60 |
| R4sampled | ppo_g13_s3_stoch | 0.10 | 0.69 |
| R4det | ppo_g13_s4 | 0.11 | 0.75 |
| R4sampled | ppo_g13_s4_stoch | 0.10 | 0.69 |
| R4det | ppo_g13_s5 | 0.09 | 0.62 |
| R4sampled | ppo_g13_s5_stoch | 0.13 | 1.02 |
| PRin | prin_ppo_g13_s3 | 0.09 | 0.62 |
| PRin | prin_ppo_g13_s4 | 0.09 | 0.61 |
| PRin | prin_ppo_g13_s5 | 0.09 | 0.76 |
| PRinev | prinev_ppo_g13_s3 | 0.09 | 0.64 |
| PRinev | prinev_ppo_g13_s4 | 0.09 | 0.57 |
| PRinev | prinev_ppo_g13_s5 | 0.11 | 0.82 |
| PRinyk | prinyk_ppo_g13_s3 | 0.10 | 0.65 |
| PRinyk | prinyk_ppo_g13_s4 | 0.10 | 0.68 |
| PRinyk | prinyk_ppo_g13_s5 | 0.10 | 0.83 |
| PRrs | prrs_ppo_g13_s3 | 0.09 | 0.58 |
| PRrs | prrs_ppo_g13_s4 | 0.09 | 0.70 |
| PRrs | prrs_ppo_g13_s5 | 0.10 | 0.77 |
| PRrsev | prrsev_ppo_g13_s3 | 0.09 | 0.69 |
| PRrsev | prrsev_ppo_g13_s4 | 0.10 | 0.72 |
| PRrsev | prrsev_ppo_g13_s5 | 0.09 | 0.73 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.10 | 0.72 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.10 | 0.68 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.10 | 0.87 |
| R3ev | rpev_ppo_g13_s3 | 0.09 | 0.63 |
| R3ev | rpev_ppo_g13_s4 | 0.08 | 0.65 |
| R3ev | rpev_ppo_g13_s5 | 0.10 | 0.77 |
| R1p | rpmean_ppo_g13_s3 | 0.06 | 0.43 |
| R1p | rpmean_ppo_g13_s4 | 0.06 | 0.50 |
| R1p | rpmean_ppo_g13_s5 | 0.06 | 0.53 |
| R3a | rpmed_ppo_g13_s3 | 0.09 | 0.60 |
| R3a | rpmed_ppo_g13_s4 | 0.06 | 0.63 |
| R3a | rpmed_ppo_g13_s5 | 0.11 | 0.97 |
| R3b | rpyoke_ppo_g13_s3 | 0.09 | 0.68 |
| R3b | rpyoke_ppo_g13_s4 | 0.09 | 0.63 |
| R3b | rpyoke_ppo_g13_s5 | 0.11 | 0.99 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.05* |
| schedule_tuned | - | +0.17* |
| schedule_replay | ppo_g13 | +0.24* / +0.27* / +0.61* |
| discovery | ppo_g13 | +0.07* / +0.10* / +0.43* |
| feedback_det | ppo_g13 | +0.00 / +0.12 / -0.35* |
| feedback_sampled | ppo_g13 | +0.01 / +0.06 / +0.03 |
| noise | ppo_g13 | +0.08 / -0.00 / +0.03 |
| policy_mean | ppo_g13 | +0.06 / +0.14* / +0.17* |
| beyond_mean | ppo_g13 | +0.18* / +0.25* / +0.09* |
| vs_bar_det | ppo_g13 | +0.07* / +0.22* / +0.09* |
| vs_bar_sampled | ppo_g13 | +0.16* / +0.15* / +0.48* |
| vs_best10_det | ppo_g13 | +0.00 / +0.15 / +0.02 |
| total_det | ppo_g13 | +0.29* / +0.44* / +0.31* |
| partial_in_det | ppo_g13 | -0.01 / +0.14 / -0.14 |
| partial_rs_det | ppo_g13 | +0.02 / +0.06 / -0.15* |
| partial_in_sampled | ppo_g13 | +0.04 / +0.00 / +0.19 |
| partial_rs_sampled | ppo_g13 | -0.03 / +0.01 / +0.15 |
| vs_schedule_det | ppo_g13 | +0.07* / +0.22* / +0.09* |
| vs_schedule_sampled | ppo_g13 | +0.16* / +0.15* / +0.48* |
| event_clock | ppo_g13 | +0.02 / +0.01 / -0.20 |
| feedback_event_det | ppo_g13 | -0.02 / +0.10 / -0.14* |
| partial_in_event_det | ppo_g13 | -0.04 / +0.18 / -0.20 |
| partial_rs_event_det | ppo_g13 | -0.08 / +0.04 / -0.11* |

## ues13_f23_d20 (Katsuura), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | 1.50 |
| R1 | static | 0.27 | 4.31 |
| R1 | static_t1 | 0.15 | 3.55 |
| R1 | static_t2 | 0.12 | 3.80 |
| R1 | static_t3 | 0.43 | 5.51 |
| R1 | static_t4 | 0.00 | 3.58 |
| R1 | static_t5 | 0.01 | 3.23 |
| R1 | static_t6 | 0.01 | 2.58 |
| R1 | static_t7 | 0.01 | 3.17 |
| R1 | static_t8 | 0.00 | 3.40 |
| R1 | static_t9 | 0.01 | 5.00 |
| R2 | sched3 | 0.48 | 5.20 |
| R2 | sched3_t1 | 0.54 | 5.72 |
| R2 | sched3_t2 | 0.43 | 5.43 |
| R2 | sched3_t3 | 0.52 | 6.20 |
| R2 | sched3_t4 | 0.81 | 7.19 |
| R2 | sched3_t5 | 0.57 | 6.06 |
| R2 | sched3_t6 | 0.90 | 7.53 |
| R2 | sched3_t7 | 0.37 | 5.11 |
| R2 | sched3_t8 | 0.64 | 5.98 |
| R2 | sched3_t9 | 0.67 | 6.50 |
| R4det | ppo_g13_s3 | 0.94 | 7.81 |
| R4sampled | ppo_g13_s3_stoch | 0.93 | 7.67 |
| R4det | ppo_g13_s4 | 0.86 | 7.44 |
| R4sampled | ppo_g13_s4_stoch | 0.87 | 7.50 |
| R4det | ppo_g13_s5 | 0.96 | 7.84 |
| R4sampled | ppo_g13_s5_stoch | 0.94 | 7.76 |
| PRin | prin_ppo_g13_s3 | 0.88 | 7.45 |
| PRin | prin_ppo_g13_s4 | 0.74 | 6.79 |
| PRin | prin_ppo_g13_s5 | 0.83 | 7.25 |
| PRinev | prinev_ppo_g13_s3 | 0.86 | 7.39 |
| PRinev | prinev_ppo_g13_s4 | 0.80 | 7.13 |
| PRinev | prinev_ppo_g13_s5 | 0.93 | 7.68 |
| PRinyk | prinyk_ppo_g13_s3 | 0.92 | 7.61 |
| PRinyk | prinyk_ppo_g13_s4 | 0.79 | 7.14 |
| PRinyk | prinyk_ppo_g13_s5 | 0.88 | 7.51 |
| PRrs | prrs_ppo_g13_s3 | 0.60 | 5.85 |
| PRrs | prrs_ppo_g13_s4 | 0.66 | 6.41 |
| PRrs | prrs_ppo_g13_s5 | 0.92 | 7.70 |
| PRrsev | prrsev_ppo_g13_s3 | 0.95 | 7.78 |
| PRrsev | prrsev_ppo_g13_s4 | 0.82 | 7.18 |
| PRrsev | prrsev_ppo_g13_s5 | 0.96 | 7.80 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.68 | 6.26 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.75 | 7.10 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.88 | 7.41 |
| R3ev | rpev_ppo_g13_s3 | 0.93 | 7.70 |
| R3ev | rpev_ppo_g13_s4 | 0.85 | 7.33 |
| R3ev | rpev_ppo_g13_s5 | 0.95 | 7.81 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | 1.50 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | 1.70 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | 1.35 |
| R3a | rpmed_ppo_g13_s3 | 0.49 | 5.43 |
| R3a | rpmed_ppo_g13_s4 | 0.60 | 6.23 |
| R3a | rpmed_ppo_g13_s5 | 0.92 | 7.74 |
| R3b | rpyoke_ppo_g13_s3 | 0.64 | 6.31 |
| R3b | rpyoke_ppo_g13_s4 | 0.80 | 7.08 |
| R3b | rpyoke_ppo_g13_s5 | 0.83 | 7.31 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +4.00* |
| schedule_tuned | - | +1.68* |
| schedule_replay | ppo_g13 | -0.08 / +0.72* / +2.23* |
| discovery | ppo_g13 | -1.76* / -0.96* / +0.55* |
| feedback_det | ppo_g13 | +2.38* / +1.21* / +0.11 |
| feedback_sampled | ppo_g13 | +1.36* / +0.42* / +0.45* |
| noise | ppo_g13 | +0.89* / +0.85* / -0.43* |
| policy_mean | ppo_g13 | -4.00* / -3.80* / -4.15* |
| beyond_mean | ppo_g13 | +6.30* / +5.74* / +6.49* |
| vs_bar_det | ppo_g13 | +0.62* / +0.26 / +0.66* |
| vs_bar_sampled | ppo_g13 | +0.48* / +0.31 / +0.58* |
| vs_best10_det | ppo_g13 | +0.27 / -0.09 / +0.31 |
| total_det | ppo_g13 | +6.30* / +5.94* / +6.34* |
| partial_in_det | ppo_g13 | +0.36* / +0.66* / +0.60* |
| partial_rs_det | ppo_g13 | +1.95* / +1.03* / +0.14 |
| partial_in_sampled | ppo_g13 | +0.05 / +0.36* / +0.25 |
| partial_rs_sampled | ppo_g13 | +1.41* / +0.39 / +0.35 |
| vs_schedule_det | ppo_g13 | +0.62* / +0.26 / +0.66* |
| vs_schedule_sampled | ppo_g13 | +0.48* / +0.31 / +0.58* |
| event_clock | ppo_g13 | +2.27* / +1.10* / +0.08 |
| feedback_event_det | ppo_g13 | +0.11 / +0.11 / +0.03 |
| partial_in_event_det | ppo_g13 | +0.42* / +0.31* / +0.16 |
| partial_rs_event_det | ppo_g13 | +0.02 / +0.26 / +0.04 |

## ues13_f24_d20 (LunacekBiRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -0.90 |
| R1 | static | 0.00 | -0.85 |
| R1 | static_t1 | 0.00 | -0.81 |
| R1 | static_t2 | 0.00 | -0.82 |
| R1 | static_t3 | 0.00 | -0.88 |
| R1 | static_t4 | 0.00 | -0.83 |
| R1 | static_t5 | 0.00 | -0.90 |
| R1 | static_t6 | 0.00 | -0.78 |
| R1 | static_t7 | 0.00 | -0.83 |
| R1 | static_t8 | 0.00 | -0.90 |
| R1 | static_t9 | 0.00 | -0.78 |
| R2 | sched3 | 0.00 | -0.74 |
| R2 | sched3_t1 | 0.00 | -0.78 |
| R2 | sched3_t2 | 0.00 | -0.76 |
| R2 | sched3_t3 | 0.00 | -0.73 |
| R2 | sched3_t4 | 0.00 | -0.83 |
| R2 | sched3_t5 | 0.00 | -0.70 |
| R2 | sched3_t6 | 0.00 | -0.77 |
| R2 | sched3_t7 | 0.00 | -0.75 |
| R2 | sched3_t8 | 0.00 | -0.77 |
| R2 | sched3_t9 | 0.00 | -0.71 |
| R4det | ppo_g13_s3 | 0.00 | -0.44 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -0.48 |
| R4det | ppo_g13_s4 | 0.00 | -0.48 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -0.51 |
| R4det | ppo_g13_s5 | 0.00 | -0.52 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -0.60 |
| PRin | prin_ppo_g13_s3 | 0.00 | -0.52 |
| PRin | prin_ppo_g13_s4 | 0.00 | -0.54 |
| PRin | prin_ppo_g13_s5 | 0.00 | -0.60 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -0.53 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -0.53 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -0.58 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -0.57 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -0.58 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -0.73 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -0.56 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -0.51 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -0.58 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -0.50 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -0.45 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -0.62 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -0.59 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -0.62 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -0.67 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -0.55 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -0.49 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -0.56 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -0.69 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.08 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -0.82 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -0.54 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -0.45 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -0.57 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -0.56 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -0.55 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -0.62 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.08* |
| schedule_tuned | - | +0.09* |
| schedule_replay | ppo_g13 | +0.28* / +0.37* / +0.25* |
| discovery | ppo_g13 | +0.19* / +0.28* / +0.16* |
| feedback_det | ppo_g13 | +0.11* / -0.04 / +0.05 |
| feedback_sampled | ppo_g13 | +0.08 / +0.04 / +0.02 |
| noise | ppo_g13 | -0.01 / -0.11* / -0.04 |
| policy_mean | ppo_g13 | +0.13* / -0.26* / +0.00 |
| beyond_mean | ppo_g13 | +0.25* / +0.59* / +0.30* |
| vs_bar_det | ppo_g13 | +0.29* / +0.25* / +0.21* |
| vs_bar_sampled | ppo_g13 | +0.25* / +0.22* / +0.13* |
| vs_best10_det | ppo_g13 | +0.33* / +0.29* / +0.25* |
| total_det | ppo_g13 | +0.46* / +0.41* / +0.38* |
| partial_in_det | ppo_g13 | +0.08 / +0.06 / +0.08* |
| partial_rs_det | ppo_g13 | +0.12* / +0.03 / +0.06 |
| partial_in_sampled | ppo_g13 | +0.09* / +0.07 / +0.13* |
| partial_rs_sampled | ppo_g13 | +0.11* / +0.11* / +0.07 |
| vs_schedule_det | ppo_g13 | +0.29* / +0.25* / +0.21* |
| vs_schedule_sampled | ppo_g13 | +0.25* / +0.22* / +0.13* |
| event_clock | ppo_g13 | -0.01 / -0.04 / +0.01 |
| feedback_event_det | ppo_g13 | +0.11* / +0.00 / +0.04 |
| partial_in_event_det | ppo_g13 | +0.10* / +0.04 / +0.06 |
| partial_rs_event_det | ppo_g13 | +0.06 / -0.03 / +0.10* |

## ues13_cec22_f02_d20 (CEC22-Rosenbrock), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.35 | 1.78 |
| R1 | static | 0.87 | 7.19 |
| R1 | static_t1 | 0.77 | 5.94 |
| R1 | static_t2 | 0.95 | 7.53 |
| R1 | static_t3 | 0.70 | 5.53 |
| R1 | static_t4 | 0.87 | 6.75 |
| R1 | static_t5 | 0.73 | 6.64 |
| R1 | static_t6 | 0.70 | 5.36 |
| R1 | static_t7 | 0.92 | 7.32 |
| R1 | static_t8 | 0.63 | 5.32 |
| R1 | static_t9 | 0.85 | 7.18 |
| R2 | sched3 | 0.87 | 7.19 |
| R2 | sched3_t1 | 0.82 | 6.27 |
| R2 | sched3_t2 | 0.95 | 7.53 |
| R2 | sched3_t3 | 0.62 | 4.31 |
| R2 | sched3_t4 | 0.80 | 6.07 |
| R2 | sched3_t5 | 0.93 | 7.36 |
| R2 | sched3_t6 | 0.85 | 6.57 |
| R2 | sched3_t7 | 0.83 | 6.60 |
| R2 | sched3_t8 | 0.95 | 7.60 |
| R2 | sched3_t9 | 0.78 | 6.15 |
| R4det | ppo_g13_s3 | 0.98 | 7.90 |
| R4sampled | ppo_g13_s3_stoch | 0.98 | 7.91 |
| R4det | ppo_g13_s4 | 0.90 | 7.03 |
| R4sampled | ppo_g13_s4_stoch | 0.85 | 6.62 |
| R4det | ppo_g13_s5 | 0.98 | 7.84 |
| R4sampled | ppo_g13_s5_stoch | 0.93 | 7.43 |
| PRin | prin_ppo_g13_s3 | 0.98 | 7.84 |
| PRin | prin_ppo_g13_s4 | 0.82 | 6.23 |
| PRin | prin_ppo_g13_s5 | 0.95 | 7.71 |
| PRinev | prinev_ppo_g13_s3 | 0.97 | 7.68 |
| PRinev | prinev_ppo_g13_s4 | 0.80 | 6.10 |
| PRinev | prinev_ppo_g13_s5 | 0.92 | 7.28 |
| PRinyk | prinyk_ppo_g13_s3 | 0.98 | 7.91 |
| PRinyk | prinyk_ppo_g13_s4 | 0.95 | 7.52 |
| PRinyk | prinyk_ppo_g13_s5 | 0.92 | 7.22 |
| PRrs | prrs_ppo_g13_s3 | 1.00 | 8.00 |
| PRrs | prrs_ppo_g13_s4 | 0.70 | 5.21 |
| PRrs | prrs_ppo_g13_s5 | 0.83 | 6.57 |
| PRrsev | prrsev_ppo_g13_s3 | 0.97 | 7.68 |
| PRrsev | prrsev_ppo_g13_s4 | 0.88 | 6.91 |
| PRrsev | prrsev_ppo_g13_s5 | 0.92 | 7.46 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.98 | 7.84 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.85 | 6.57 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.88 | 6.98 |
| R3ev | rpev_ppo_g13_s3 | 0.97 | 7.68 |
| R3ev | rpev_ppo_g13_s4 | 0.90 | 7.05 |
| R3ev | rpev_ppo_g13_s5 | 0.92 | 7.37 |
| R1p | rpmean_ppo_g13_s3 | 0.67 | 6.48 |
| R1p | rpmean_ppo_g13_s4 | 0.33 | 1.62 |
| R1p | rpmean_ppo_g13_s5 | 0.32 | 1.45 |
| R3a | rpmed_ppo_g13_s3 | 0.98 | 7.84 |
| R3a | rpmed_ppo_g13_s4 | 0.77 | 5.80 |
| R3a | rpmed_ppo_g13_s5 | 0.93 | 7.42 |
| R3b | rpyoke_ppo_g13_s3 | 0.93 | 7.36 |
| R3b | rpyoke_ppo_g13_s4 | 0.92 | 7.23 |
| R3b | rpyoke_ppo_g13_s5 | 0.92 | 7.36 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +4.96* |
| schedule_tuned | - | +0.44 |
| schedule_replay | ppo_g13 | +1.09* / -0.95 / +0.67 |
| discovery | ppo_g13 | +0.65* / -1.39* / +0.23 |
| feedback_det | ppo_g13 | +0.06 / +1.23* / +0.42 |
| feedback_sampled | ppo_g13 | +0.55 / -0.61 / +0.07 |
| noise | ppo_g13 | -0.48 / +1.43* / -0.06 |
| policy_mean | ppo_g13 | -0.27 / -5.13* / -5.30* |
| beyond_mean | ppo_g13 | +1.42* / +5.41* / +6.39* |
| vs_bar_det | ppo_g13 | +1.15* / +0.29 / +1.09* |
| vs_bar_sampled | ppo_g13 | +1.16* / -0.13 / +0.68 |
| vs_best10_det | ppo_g13 | +1.15* / +0.29 / +1.09* |
| total_det | ppo_g13 | +6.11* / +5.25* / +6.05* |
| partial_in_det | ppo_g13 | +0.06 / +0.80 / +0.12 |
| partial_rs_det | ppo_g13 | -0.10 / +1.83* / +1.27* |
| partial_in_sampled | ppo_g13 | +0.00 / -0.90 / +0.21 |
| partial_rs_sampled | ppo_g13 | +0.07 / +0.05 / +0.44 |
| vs_schedule_det | ppo_g13 | +0.71* / -0.16 / +0.65 |
| vs_schedule_sampled | ppo_g13 | +0.72* / -0.57 / +0.23 |
| event_clock | ppo_g13 | -0.16 / +1.25* / -0.05 |
| feedback_event_det | ppo_g13 | +0.22 / -0.02 / +0.47 |
| partial_in_event_det | ppo_g13 | +0.22 / +0.93 / +0.56 |
| partial_rs_event_det | ppo_g13 | +0.22 / +0.12 / +0.38 |

## ues13_cec22_f02_d20 (CEC22-Rosenbrock), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.59 | 4.31 |
| R1 | static | 0.85 | 6.74 |
| R1 | static_t1 | 0.80 | 6.27 |
| R1 | static_t2 | 0.81 | 6.31 |
| R1 | static_t3 | 0.70 | 5.49 |
| R1 | static_t4 | 0.89 | 7.02 |
| R1 | static_t5 | 0.70 | 5.67 |
| R1 | static_t6 | 0.76 | 5.89 |
| R1 | static_t7 | 0.85 | 6.79 |
| R1 | static_t8 | 0.74 | 5.99 |
| R1 | static_t9 | 0.84 | 6.78 |
| R2 | sched3 | 0.85 | 6.74 |
| R2 | sched3_t1 | 0.81 | 6.38 |
| R2 | sched3_t2 | 0.81 | 6.31 |
| R2 | sched3_t3 | 0.74 | 5.66 |
| R2 | sched3_t4 | 0.82 | 6.41 |
| R2 | sched3_t5 | 0.79 | 6.13 |
| R2 | sched3_t6 | 0.81 | 6.30 |
| R2 | sched3_t7 | 0.91 | 7.25 |
| R2 | sched3_t8 | 0.89 | 7.04 |
| R2 | sched3_t9 | 0.81 | 6.47 |
| R4det | ppo_g13_s3 | 0.94 | 7.58 |
| R4sampled | ppo_g13_s3_stoch | 0.92 | 7.37 |
| R4det | ppo_g13_s4 | 0.83 | 6.49 |
| R4sampled | ppo_g13_s4_stoch | 0.87 | 6.83 |
| R4det | ppo_g13_s5 | 0.91 | 7.19 |
| R4sampled | ppo_g13_s5_stoch | 0.91 | 7.24 |
| PRin | prin_ppo_g13_s3 | 0.92 | 7.36 |
| PRin | prin_ppo_g13_s4 | 0.86 | 6.75 |
| PRin | prin_ppo_g13_s5 | 0.91 | 7.19 |
| PRinev | prinev_ppo_g13_s3 | 0.97 | 7.81 |
| PRinev | prinev_ppo_g13_s4 | 0.83 | 6.48 |
| PRinev | prinev_ppo_g13_s5 | 0.95 | 7.55 |
| PRinyk | prinyk_ppo_g13_s3 | 0.95 | 7.55 |
| PRinyk | prinyk_ppo_g13_s4 | 0.82 | 6.39 |
| PRinyk | prinyk_ppo_g13_s5 | 0.88 | 6.93 |
| PRrs | prrs_ppo_g13_s3 | 0.97 | 7.74 |
| PRrs | prrs_ppo_g13_s4 | 0.72 | 5.52 |
| PRrs | prrs_ppo_g13_s5 | 0.85 | 6.77 |
| PRrsev | prrsev_ppo_g13_s3 | 0.93 | 7.44 |
| PRrsev | prrsev_ppo_g13_s4 | 0.84 | 6.57 |
| PRrsev | prrsev_ppo_g13_s5 | 0.88 | 6.92 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.91 | 7.24 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.83 | 6.49 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.90 | 7.10 |
| R3ev | rpev_ppo_g13_s3 | 0.91 | 7.24 |
| R3ev | rpev_ppo_g13_s4 | 0.86 | 6.75 |
| R3ev | rpev_ppo_g13_s5 | 0.91 | 7.24 |
| R1p | rpmean_ppo_g13_s3 | 0.84 | 7.01 |
| R1p | rpmean_ppo_g13_s4 | 0.60 | 4.42 |
| R1p | rpmean_ppo_g13_s5 | 0.59 | 4.31 |
| R3a | rpmed_ppo_g13_s3 | 0.94 | 7.47 |
| R3a | rpmed_ppo_g13_s4 | 0.69 | 5.26 |
| R3a | rpmed_ppo_g13_s5 | 0.90 | 7.18 |
| R3b | rpyoke_ppo_g13_s3 | 0.89 | 7.02 |
| R3b | rpyoke_ppo_g13_s4 | 0.87 | 6.84 |
| R3b | rpyoke_ppo_g13_s5 | 0.91 | 7.20 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +2.71* |
| schedule_tuned | - | -0.28 |
| schedule_replay | ppo_g13 | +0.44 / -1.76* / +0.15 |
| discovery | ppo_g13 | +0.73* / -1.48* / +0.44 |
| feedback_det | ppo_g13 | +0.11 / +1.23* / +0.02 |
| feedback_sampled | ppo_g13 | +0.35 / -0.01 / +0.04 |
| noise | ppo_g13 | -0.45 / +1.58* / +0.03 |
| policy_mean | ppo_g13 | -0.01 / -2.60* / -2.71* |
| beyond_mean | ppo_g13 | +0.57 / +2.06* / +2.88* |
| vs_bar_det | ppo_g13 | +0.55 / -0.54 / +0.17 |
| vs_bar_sampled | ppo_g13 | +0.34 / -0.19 / +0.22 |
| vs_best10_det | ppo_g13 | +0.55 / -0.54 / +0.17 |
| total_det | ppo_g13 | +3.27* / +2.18* / +2.88* |
| partial_in_det | ppo_g13 | +0.22 / -0.26 / +0.01 |
| partial_rs_det | ppo_g13 | -0.16 / +0.97* / +0.43 |
| partial_in_sampled | ppo_g13 | -0.18 / +0.44 / +0.31 |
| partial_rs_sampled | ppo_g13 | +0.12 / +0.35 / +0.14 |
| vs_schedule_det | ppo_g13 | +0.84* / -0.25 / +0.45 |
| vs_schedule_sampled | ppo_g13 | +0.63* / +0.09 / +0.50* |
| event_clock | ppo_g13 | -0.23 / +1.49* / +0.07 |
| feedback_event_det | ppo_g13 | +0.34 / -0.26 / -0.05 |
| partial_in_event_det | ppo_g13 | -0.24 / +0.00 / -0.36* |
| partial_rs_event_det | ppo_g13 | +0.13 / -0.09 / +0.27 |

## ues13_cec22_f04_d20 (CEC22-StepRastrigin), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.45 |
| R1 | static | 0.00 | -0.40 |
| R1 | static_t1 | 0.00 | 0.91 |
| R1 | static_t2 | 0.00 | -0.30 |
| R1 | static_t3 | 0.00 | -0.40 |
| R1 | static_t4 | 0.05 | -0.03 |
| R1 | static_t5 | 0.27 | 2.64 |
| R1 | static_t6 | 0.05 | 0.94 |
| R1 | static_t7 | 0.12 | 0.74 |
| R1 | static_t8 | 0.08 | 0.34 |
| R1 | static_t9 | 0.00 | -0.15 |
| R2 | sched3 | 0.50 | 3.90 |
| R2 | sched3_t1 | 0.30 | 2.40 |
| R2 | sched3_t2 | 0.47 | 3.67 |
| R2 | sched3_t3 | 0.62 | 4.89 |
| R2 | sched3_t4 | 0.43 | 5.49 |
| R2 | sched3_t5 | 0.45 | 3.55 |
| R2 | sched3_t6 | 0.47 | 3.64 |
| R2 | sched3_t7 | 0.38 | 2.94 |
| R2 | sched3_t8 | 0.47 | 3.69 |
| R2 | sched3_t9 | 0.50 | 3.90 |
| R4det | ppo_g13_s3 | 0.68 | 5.46 |
| R4sampled | ppo_g13_s3_stoch | 0.53 | 4.22 |
| R4det | ppo_g13_s4 | 0.70 | 5.60 |
| R4sampled | ppo_g13_s4_stoch | 0.75 | 6.05 |
| R4det | ppo_g13_s5 | 0.78 | 6.26 |
| R4sampled | ppo_g13_s5_stoch | 0.82 | 6.53 |
| PRin | prin_ppo_g13_s3 | 0.58 | 4.63 |
| PRin | prin_ppo_g13_s4 | 0.75 | 5.99 |
| PRin | prin_ppo_g13_s5 | 0.80 | 6.40 |
| PRinev | prinev_ppo_g13_s3 | 0.58 | 4.63 |
| PRinev | prinev_ppo_g13_s4 | 0.75 | 5.99 |
| PRinev | prinev_ppo_g13_s5 | 0.82 | 6.53 |
| PRinyk | prinyk_ppo_g13_s3 | 0.63 | 5.03 |
| PRinyk | prinyk_ppo_g13_s4 | 0.72 | 5.71 |
| PRinyk | prinyk_ppo_g13_s5 | 0.75 | 6.00 |
| PRrs | prrs_ppo_g13_s3 | 0.63 | 5.03 |
| PRrs | prrs_ppo_g13_s4 | 0.83 | 6.66 |
| PRrs | prrs_ppo_g13_s5 | 0.73 | 5.86 |
| PRrsev | prrsev_ppo_g13_s3 | 0.63 | 5.03 |
| PRrsev | prrsev_ppo_g13_s4 | 0.83 | 6.66 |
| PRrsev | prrsev_ppo_g13_s5 | 0.72 | 5.73 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.72 | 5.68 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.75 | 6.00 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.85 | 6.80 |
| R3ev | rpev_ppo_g13_s3 | 0.67 | 5.30 |
| R3ev | rpev_ppo_g13_s4 | 0.77 | 6.13 |
| R3ev | rpev_ppo_g13_s5 | 0.85 | 6.80 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.37 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.36 |
| R1p | rpmean_ppo_g13_s5 | 0.62 | 4.93 |
| R3a | rpmed_ppo_g13_s3 | 0.67 | 5.28 |
| R3a | rpmed_ppo_g13_s4 | 0.77 | 6.12 |
| R3a | rpmed_ppo_g13_s5 | 0.85 | 6.80 |
| R3b | rpyoke_ppo_g13_s3 | 0.70 | 5.58 |
| R3b | rpyoke_ppo_g13_s4 | 0.73 | 5.84 |
| R3b | rpyoke_ppo_g13_s5 | 0.75 | 5.99 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +4.08* |
| schedule_tuned | - | +2.86* |
| schedule_replay | ppo_g13 | +2.64* / +3.49* / +4.16* |
| discovery | ppo_g13 | -0.21 / +0.63 / +1.31* |
| feedback_det | ppo_g13 | +0.18 / -0.53 / -0.54 |
| feedback_sampled | ppo_g13 | -1.35 / +0.21 / +0.54 |
| noise | ppo_g13 | +0.30 / -0.28 / -0.81 |
| policy_mean | ppo_g13 | -4.01* / -4.00* / +2.29* |
| beyond_mean | ppo_g13 | +6.83* / +6.95* / +1.33* |
| vs_bar_det | ppo_g13 | -0.04 / +0.10 / +0.76 |
| vs_bar_sampled | ppo_g13 | -1.27 / +0.56 / +1.03 |
| vs_best10_det | ppo_g13 | -0.04 / +0.10 / +0.76 |
| total_det | ppo_g13 | +6.91* / +7.04* / +7.71* |
| partial_in_det | ppo_g13 | +0.82 / -0.39 / -0.14 |
| partial_rs_det | ppo_g13 | +0.43 / -1.06 / +0.40 |
| partial_in_sampled | ppo_g13 | -0.80 / +0.34 / +0.53 |
| partial_rs_sampled | ppo_g13 | -1.46 / +0.05 / -0.27 |
| vs_schedule_det | ppo_g13 | -0.04 / +0.10 / +0.76 |
| vs_schedule_sampled | ppo_g13 | -1.27 / +0.56 / +1.03 |
| event_clock | ppo_g13 | +0.02 / +0.01 / +0.00 |
| feedback_event_det | ppo_g13 | +0.16 / -0.53 / -0.54 |
| partial_in_event_det | ppo_g13 | +0.82 / -0.39 / -0.28 |
| partial_rs_event_det | ppo_g13 | +0.43 / -1.06 / +0.52 |

## ues13_cec22_f04_d20 (CEC22-StepRastrigin), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.43 |
| R1 | static | 0.00 | -0.09 |
| R1 | static_t1 | 0.16 | 2.73 |
| R1 | static_t2 | 0.28 | 2.13 |
| R1 | static_t3 | 0.06 | 0.13 |
| R1 | static_t4 | 0.07 | 0.28 |
| R1 | static_t5 | 0.44 | 4.12 |
| R1 | static_t6 | 0.16 | 1.82 |
| R1 | static_t7 | 0.18 | 1.26 |
| R1 | static_t8 | 0.14 | 0.87 |
| R1 | static_t9 | 0.00 | 0.78 |
| R2 | sched3 | 0.78 | 6.21 |
| R2 | sched3_t1 | 0.50 | 3.97 |
| R2 | sched3_t2 | 0.62 | 5.02 |
| R2 | sched3_t3 | 0.59 | 4.68 |
| R2 | sched3_t4 | 0.57 | 5.32 |
| R2 | sched3_t5 | 0.63 | 5.08 |
| R2 | sched3_t6 | 0.62 | 5.00 |
| R2 | sched3_t7 | 0.57 | 4.50 |
| R2 | sched3_t8 | 0.74 | 5.90 |
| R2 | sched3_t9 | 0.57 | 4.50 |
| R4det | ppo_g13_s3 | 0.64 | 5.10 |
| R4sampled | ppo_g13_s3_stoch | 0.72 | 5.75 |
| R4det | ppo_g13_s4 | 0.81 | 6.54 |
| R4sampled | ppo_g13_s4_stoch | 0.84 | 6.77 |
| R4det | ppo_g13_s5 | 0.83 | 6.64 |
| R4sampled | ppo_g13_s5_stoch | 0.89 | 7.12 |
| PRin | prin_ppo_g13_s3 | 0.70 | 5.59 |
| PRin | prin_ppo_g13_s4 | 0.81 | 6.68 |
| PRin | prin_ppo_g13_s5 | 0.89 | 7.12 |
| PRinev | prinev_ppo_g13_s3 | 0.69 | 5.51 |
| PRinev | prinev_ppo_g13_s4 | 0.81 | 6.67 |
| PRinev | prinev_ppo_g13_s5 | 0.90 | 7.19 |
| PRinyk | prinyk_ppo_g13_s3 | 0.73 | 5.82 |
| PRinyk | prinyk_ppo_g13_s4 | 0.80 | 6.47 |
| PRinyk | prinyk_ppo_g13_s5 | 0.78 | 6.30 |
| PRrs | prrs_ppo_g13_s3 | 0.69 | 5.50 |
| PRrs | prrs_ppo_g13_s4 | 0.84 | 6.70 |
| PRrs | prrs_ppo_g13_s5 | 0.91 | 7.28 |
| PRrsev | prrsev_ppo_g13_s3 | 0.66 | 5.26 |
| PRrsev | prrsev_ppo_g13_s4 | 0.84 | 6.70 |
| PRrsev | prrsev_ppo_g13_s5 | 0.92 | 7.35 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.73 | 5.83 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.82 | 6.63 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.86 | 6.88 |
| R3ev | rpev_ppo_g13_s3 | 0.73 | 5.82 |
| R3ev | rpev_ppo_g13_s4 | 0.76 | 6.07 |
| R3ev | rpev_ppo_g13_s5 | 0.86 | 6.88 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.31 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.34 |
| R1p | rpmean_ppo_g13_s5 | 0.81 | 6.48 |
| R3a | rpmed_ppo_g13_s3 | 0.70 | 5.58 |
| R3a | rpmed_ppo_g13_s4 | 0.76 | 6.07 |
| R3a | rpmed_ppo_g13_s5 | 0.87 | 6.96 |
| R3b | rpyoke_ppo_g13_s3 | 0.76 | 6.06 |
| R3b | rpyoke_ppo_g13_s4 | 0.83 | 6.64 |
| R3b | rpyoke_ppo_g13_s5 | 0.85 | 6.80 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +5.56* |
| schedule_tuned | - | +1.19* |
| schedule_replay | ppo_g13 | +1.45* / +1.95* / +2.83* |
| discovery | ppo_g13 | +0.26 / +0.75 / +1.64* |
| feedback_det | ppo_g13 | -0.48 / +0.47 / -0.32 |
| feedback_sampled | ppo_g13 | -0.31 / +0.13 / +0.32 |
| noise | ppo_g13 | +0.48 / +0.57 / -0.16 |
| policy_mean | ppo_g13 | -5.43* / -5.46* / +2.35* |
| beyond_mean | ppo_g13 | +6.41* / +7.87* / +0.16 |
| vs_bar_det | ppo_g13 | -0.22 / +1.22* / +1.32* |
| vs_bar_sampled | ppo_g13 | +0.44 / +1.45* / +1.80* |
| vs_best10_det | ppo_g13 | -0.22 / +1.22* / +1.32* |
| total_det | ppo_g13 | +6.53* / +7.97* / +8.07* |
| partial_in_det | ppo_g13 | -0.49 / -0.14 / -0.48 |
| partial_rs_det | ppo_g13 | -0.40 / -0.17 / -0.64 |
| partial_in_sampled | ppo_g13 | -0.06 / +0.30 / +0.82* |
| partial_rs_sampled | ppo_g13 | -0.08 / +0.13 / +0.24 |
| vs_schedule_det | ppo_g13 | -0.22 / +1.22* / +1.32* |
| vs_schedule_sampled | ppo_g13 | +0.44 / +1.45* / +1.80* |
| event_clock | ppo_g13 | +0.25 / +0.00 / -0.08 |
| feedback_event_det | ppo_g13 | -0.72* / +0.47 / -0.24 |
| partial_in_event_det | ppo_g13 | -0.41 / -0.13 / -0.55 |
| partial_rs_event_det | ppo_g13 | -0.16 / -0.17 / -0.71 |

## ues13_cec22_f06_d20 (CEC22-HF02), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.30 |
| R1 | static | 0.00 | -0.25 |
| R1 | static_t1 | 0.00 | -0.57 |
| R1 | static_t2 | 0.00 | -0.27 |
| R1 | static_t3 | 0.00 | -1.03 |
| R1 | static_t4 | 0.00 | -0.35 |
| R1 | static_t5 | 0.00 | -0.64 |
| R1 | static_t6 | 0.00 | -0.29 |
| R1 | static_t7 | 0.00 | -0.10 |
| R1 | static_t8 | 0.00 | -0.45 |
| R1 | static_t9 | 0.00 | -0.63 |
| R2 | sched3 | 0.00 | 0.01 |
| R2 | sched3_t1 | 0.00 | 0.03 |
| R2 | sched3_t2 | 0.00 | 0.16 |
| R2 | sched3_t3 | 0.00 | 0.02 |
| R2 | sched3_t4 | 0.00 | 0.08 |
| R2 | sched3_t5 | 0.00 | 0.16 |
| R2 | sched3_t6 | 0.00 | 0.20 |
| R2 | sched3_t7 | 0.00 | 0.13 |
| R2 | sched3_t8 | 0.00 | 0.02 |
| R2 | sched3_t9 | 0.00 | 0.01 |
| R4det | ppo_g13_s3 | 0.00 | 0.27 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | 0.24 |
| R4det | ppo_g13_s4 | 0.00 | 0.20 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | 0.20 |
| R4det | ppo_g13_s5 | 0.00 | 0.25 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | 0.28 |
| PRin | prin_ppo_g13_s3 | 0.00 | 0.31 |
| PRin | prin_ppo_g13_s4 | 0.00 | 0.22 |
| PRin | prin_ppo_g13_s5 | 0.00 | 0.25 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | 0.31 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | 0.15 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | 0.27 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | 0.28 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | 0.19 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | 0.22 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | 0.26 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | 0.15 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | 0.28 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | 0.21 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | 0.17 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | 0.29 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | 0.29 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | 0.16 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | 0.25 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | 0.31 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | 0.20 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | 0.26 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.63 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -0.19 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -1.76 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | 0.24 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | 0.03 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | 0.27 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | 0.21 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | 0.22 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | 0.16 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +1.05* |
| schedule_tuned | - | +0.33* |
| schedule_replay | ppo_g13 | +0.49* / +0.28* / +0.52* |
| discovery | ppo_g13 | +0.16* / -0.05 / +0.19* |
| feedback_det | ppo_g13 | +0.03 / +0.17* / -0.02 |
| feedback_sampled | ppo_g13 | +0.02 / -0.01 / +0.12* |
| noise | ppo_g13 | -0.03 / +0.19* / -0.12* |
| policy_mean | ppo_g13 | -1.38* / +0.06 / -1.51* |
| beyond_mean | ppo_g13 | +1.90* / +0.39* / +2.00* |
| vs_bar_det | ppo_g13 | +0.19* / +0.13* / +0.17* |
| vs_bar_sampled | ppo_g13 | +0.16* / +0.12* / +0.20* |
| vs_best10_det | ppo_g13 | +0.19* / +0.13* / +0.17* |
| total_det | ppo_g13 | +1.56* / +1.50* / +1.54* |
| partial_in_det | ppo_g13 | -0.04 / -0.02 / -0.00 |
| partial_rs_det | ppo_g13 | +0.01 / +0.05 / -0.03 |
| partial_in_sampled | ppo_g13 | -0.04 / +0.01 / +0.05 |
| partial_rs_sampled | ppo_g13 | -0.06 / +0.05 / +0.03 |
| vs_schedule_det | ppo_g13 | +0.19* / +0.13* / +0.17* |
| vs_schedule_sampled | ppo_g13 | +0.16* / +0.12* / +0.20* |
| event_clock | ppo_g13 | +0.07 / +0.17* / -0.01 |
| feedback_event_det | ppo_g13 | -0.04 / +0.01 / -0.01 |
| partial_in_event_det | ppo_g13 | -0.04 / +0.05 / -0.02 |
| partial_rs_event_det | ppo_g13 | +0.05 / +0.04 / -0.04 |

## ues13_cec22_f06_d20 (CEC22-HF02), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.24 |
| R1 | static | 0.00 | -0.57 |
| R1 | static_t1 | 0.00 | -0.63 |
| R1 | static_t2 | 0.00 | -0.59 |
| R1 | static_t3 | 0.00 | -0.75 |
| R1 | static_t4 | 0.00 | -0.65 |
| R1 | static_t5 | 0.00 | -0.66 |
| R1 | static_t6 | 0.00 | -0.41 |
| R1 | static_t7 | 0.00 | -0.44 |
| R1 | static_t8 | 0.00 | -0.68 |
| R1 | static_t9 | 0.00 | -0.45 |
| R2 | sched3 | 0.00 | -0.30 |
| R2 | sched3_t1 | 0.00 | -0.02 |
| R2 | sched3_t2 | 0.00 | -0.14 |
| R2 | sched3_t3 | 0.00 | -0.08 |
| R2 | sched3_t4 | 0.00 | 0.04 |
| R2 | sched3_t5 | 0.00 | -0.05 |
| R2 | sched3_t6 | 0.00 | 0.13 |
| R2 | sched3_t7 | 0.00 | -0.04 |
| R2 | sched3_t8 | 0.00 | 0.03 |
| R2 | sched3_t9 | 0.00 | 0.04 |
| R4det | ppo_g13_s3 | 0.00 | 0.18 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | 0.19 |
| R4det | ppo_g13_s4 | 0.00 | 0.10 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | 0.11 |
| R4det | ppo_g13_s5 | 0.00 | 0.16 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | 0.06 |
| PRin | prin_ppo_g13_s3 | 0.00 | 0.15 |
| PRin | prin_ppo_g13_s4 | 0.00 | 0.05 |
| PRin | prin_ppo_g13_s5 | 0.00 | 0.08 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | 0.17 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | 0.05 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | 0.15 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | 0.13 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | 0.06 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | 0.06 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | 0.13 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | 0.06 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | 0.16 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | 0.19 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | 0.15 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | 0.13 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | 0.17 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | 0.11 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | 0.10 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | 0.18 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | 0.12 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | 0.12 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.49 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -0.45 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -1.60 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | 0.17 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -0.00 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | 0.22 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | 0.16 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | 0.13 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | 0.12 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.67* |
| schedule_tuned | - | +0.60* |
| schedule_replay | ppo_g13 | +0.74* / +0.57* / +0.79* |
| discovery | ppo_g13 | +0.14* / -0.04 / +0.19* |
| feedback_det | ppo_g13 | +0.01 / +0.10* / -0.07 |
| feedback_sampled | ppo_g13 | +0.02 / -0.01 / -0.06 |
| noise | ppo_g13 | -0.01 / +0.13* / -0.10* |
| policy_mean | ppo_g13 | -0.92* / +0.12* / -1.03* |
| beyond_mean | ppo_g13 | +1.67* / +0.55* / +1.76* |
| vs_bar_det | ppo_g13 | +0.15* / +0.06 / +0.12* |
| vs_bar_sampled | ppo_g13 | +0.15* / +0.08 / +0.03 |
| vs_best10_det | ppo_g13 | +0.15* / +0.06 / +0.12* |
| total_det | ppo_g13 | +1.42* / +1.34* / +1.39* |
| partial_in_det | ppo_g13 | +0.04 / +0.05 / +0.07 |
| partial_rs_det | ppo_g13 | +0.05 / +0.04 / +0.00 |
| partial_in_sampled | ppo_g13 | +0.05 / +0.05 / +0.00 |
| partial_rs_sampled | ppo_g13 | +0.02 / +0.00 / -0.04 |
| vs_schedule_det | ppo_g13 | +0.15* / +0.06 / +0.12* |
| vs_schedule_sampled | ppo_g13 | +0.15* / +0.08 / +0.03 |
| event_clock | ppo_g13 | +0.00 / +0.12* / -0.10* |
| feedback_event_det | ppo_g13 | +0.01 / -0.02 / +0.03 |
| partial_in_event_det | ppo_g13 | +0.02 / +0.05 / +0.00 |
| partial_rs_event_det | ppo_g13 | -0.01 / -0.05 / +0.03 |

## ues13_cec22_f07_d20 (CEC22-HF10), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.54 |
| R1 | static | 0.00 | -0.96 |
| R1 | static_t1 | 0.00 | -0.93 |
| R1 | static_t2 | 0.00 | -0.86 |
| R1 | static_t3 | 0.00 | -0.90 |
| R1 | static_t4 | 0.00 | -1.17 |
| R1 | static_t5 | 0.00 | -1.14 |
| R1 | static_t6 | 0.00 | -1.16 |
| R1 | static_t7 | 0.00 | -0.64 |
| R1 | static_t8 | 0.00 | -1.23 |
| R1 | static_t9 | 0.00 | -0.90 |
| R2 | sched3 | 0.00 | -0.42 |
| R2 | sched3_t1 | 0.00 | -0.33 |
| R2 | sched3_t2 | 0.00 | -0.18 |
| R2 | sched3_t3 | 0.00 | -0.61 |
| R2 | sched3_t4 | 0.00 | -0.63 |
| R2 | sched3_t5 | 0.00 | -0.31 |
| R2 | sched3_t6 | 0.00 | -0.85 |
| R2 | sched3_t7 | 0.00 | -0.75 |
| R2 | sched3_t8 | 0.00 | -0.45 |
| R2 | sched3_t9 | 0.00 | -0.33 |
| R4det | ppo_g13_s3 | 0.00 | 0.02 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -0.04 |
| R4det | ppo_g13_s4 | 0.00 | 0.71 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | 0.77 |
| R4det | ppo_g13_s5 | 0.00 | -0.43 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | 0.06 |
| PRin | prin_ppo_g13_s3 | 0.00 | 0.14 |
| PRin | prin_ppo_g13_s4 | 0.00 | 0.35 |
| PRin | prin_ppo_g13_s5 | 0.00 | -0.08 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | 0.37 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | 0.25 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -0.21 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -0.12 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | 0.49 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -0.42 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -0.64 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -0.31 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -0.68 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -0.12 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | 0.35 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -0.19 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -0.27 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | 0.03 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -0.52 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -0.36 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | 0.80 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -0.01 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.03 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.56 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -1.43 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -0.23 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | 0.17 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | 0.06 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -0.31 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | 0.10 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | 0.03 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.61* |
| schedule_tuned | - | +0.60* |
| schedule_replay | ppo_g13 | +0.69* / +1.10* / +0.99* |
| discovery | ppo_g13 | +0.10 / +0.50* / +0.39 |
| feedback_det | ppo_g13 | +0.25 / +0.54 / -0.50* |
| feedback_sampled | ppo_g13 | +0.27 / +0.67* / +0.04 |
| noise | ppo_g13 | -0.07 / -0.07 / -0.03 |
| policy_mean | ppo_g13 | -0.10 / -0.63* / -0.50* |
| beyond_mean | ppo_g13 | +1.05* / +2.27* / +0.99* |
| vs_bar_det | ppo_g13 | +0.35 / +1.04* / -0.10 |
| vs_bar_sampled | ppo_g13 | +0.29 / +1.10* / +0.40 |
| vs_best10_det | ppo_g13 | +0.35 / +1.04* / -0.10 |
| total_det | ppo_g13 | +1.56* / +2.24* / +1.10* |
| partial_in_det | ppo_g13 | -0.12 / +0.36 / -0.36 |
| partial_rs_det | ppo_g13 | +0.66* / +1.02* / +0.24 |
| partial_in_sampled | ppo_g13 | +0.08 / +0.28 / +0.49 |
| partial_rs_sampled | ppo_g13 | +0.23 / +0.74* / +0.58 |
| vs_schedule_det | ppo_g13 | +0.35 / +1.04* / -0.10 |
| vs_schedule_sampled | ppo_g13 | +0.29 / +1.10* / +0.40 |
| event_clock | ppo_g13 | -0.13 / +0.63* / -0.08 |
| feedback_event_det | ppo_g13 | +0.38 / -0.09 / -0.42 |
| partial_in_event_det | ppo_g13 | -0.35 / +0.45 / -0.22 |
| partial_rs_event_det | ppo_g13 | +0.14 / +0.36 / -0.24 |

## ues13_cec22_f07_d20 (CEC22-HF10), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.56 |
| R1 | static | 0.00 | -1.07 |
| R1 | static_t1 | 0.00 | -0.93 |
| R1 | static_t2 | 0.00 | -1.16 |
| R1 | static_t3 | 0.00 | -1.13 |
| R1 | static_t4 | 0.00 | -1.24 |
| R1 | static_t5 | 0.00 | -1.23 |
| R1 | static_t6 | 0.00 | -1.21 |
| R1 | static_t7 | 0.00 | -0.95 |
| R1 | static_t8 | 0.00 | -1.16 |
| R1 | static_t9 | 0.00 | -0.99 |
| R2 | sched3 | 0.00 | -0.64 |
| R2 | sched3_t1 | 0.00 | -0.40 |
| R2 | sched3_t2 | 0.00 | -0.37 |
| R2 | sched3_t3 | 0.00 | -0.87 |
| R2 | sched3_t4 | 0.00 | -0.90 |
| R2 | sched3_t5 | 0.00 | -0.60 |
| R2 | sched3_t6 | 0.00 | -0.92 |
| R2 | sched3_t7 | 0.00 | -0.86 |
| R2 | sched3_t8 | 0.00 | -0.74 |
| R2 | sched3_t9 | 0.00 | -0.71 |
| R4det | ppo_g13_s3 | 0.00 | -0.08 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -0.40 |
| R4det | ppo_g13_s4 | 0.00 | -0.07 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | 0.01 |
| R4det | ppo_g13_s5 | 0.00 | -0.11 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -0.10 |
| PRin | prin_ppo_g13_s3 | 0.00 | -0.30 |
| PRin | prin_ppo_g13_s4 | 0.00 | 0.12 |
| PRin | prin_ppo_g13_s5 | 0.00 | -0.44 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -0.05 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | 0.17 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -0.32 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -0.29 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -0.02 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -0.15 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -0.64 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -0.32 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -0.77 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -0.20 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | 0.09 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -0.24 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -0.37 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -0.08 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -0.46 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -0.02 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | 0.12 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -0.07 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.20 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.55 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -1.48 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | 0.04 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -0.35 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -0.40 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -0.35 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -0.22 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -0.58 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.63* |
| schedule_tuned | - | +0.53* |
| schedule_replay | ppo_g13 | +0.97* / +0.58* / +0.53* |
| discovery | ppo_g13 | +0.44* / +0.05 / +0.01 |
| feedback_det | ppo_g13 | -0.12 / +0.29 / +0.29 |
| feedback_sampled | ppo_g13 | -0.05 / +0.23 / +0.49* |
| noise | ppo_g13 | -0.39 / +0.13 / -0.19 |
| policy_mean | ppo_g13 | -0.27* / -0.62* / -0.55* |
| beyond_mean | ppo_g13 | +1.12* / +1.48* / +1.37* |
| vs_bar_det | ppo_g13 | +0.32* / +0.34* / +0.30* |
| vs_bar_sampled | ppo_g13 | +0.01 / +0.42* / +0.31 |
| vs_best10_det | ppo_g13 | +0.32* / +0.34* / +0.30* |
| total_det | ppo_g13 | +1.47* / +1.49* / +1.45* |
| partial_in_det | ppo_g13 | +0.22 / -0.18 / +0.33* |
| partial_rs_det | ppo_g13 | +0.55* / +0.25 / +0.66* |
| partial_in_sampled | ppo_g13 | -0.11 / +0.03 / +0.05 |
| partial_rs_sampled | ppo_g13 | -0.03 / +0.09 / +0.36 |
| vs_schedule_det | ppo_g13 | +0.32* / +0.34* / +0.30* |
| vs_schedule_sampled | ppo_g13 | +0.01 / +0.42* / +0.31 |
| event_clock | ppo_g13 | -0.06 / +0.48* / +0.33* |
| feedback_event_det | ppo_g13 | -0.06 / -0.19 / -0.03 |
| partial_in_event_det | ppo_g13 | -0.03 / -0.24 / +0.21 |
| partial_rs_event_det | ppo_g13 | +0.11 / -0.15 / +0.13 |

## ues13_cec22_f08_d20 (CEC22-HF06), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.33 |
| R1 | static | 0.00 | -1.26 |
| R1 | static_t1 | 0.00 | -1.30 |
| R1 | static_t2 | 0.00 | -1.28 |
| R1 | static_t3 | 0.00 | -1.27 |
| R1 | static_t4 | 0.00 | -1.27 |
| R1 | static_t5 | 0.00 | -1.32 |
| R1 | static_t6 | 0.00 | -1.21 |
| R1 | static_t7 | 0.00 | -1.05 |
| R1 | static_t8 | 0.00 | -1.22 |
| R1 | static_t9 | 0.00 | -1.27 |
| R2 | sched3 | 0.00 | -1.26 |
| R2 | sched3_t1 | 0.00 | -1.28 |
| R2 | sched3_t2 | 0.00 | -0.94 |
| R2 | sched3_t3 | 0.00 | -0.87 |
| R2 | sched3_t4 | 0.00 | -1.27 |
| R2 | sched3_t5 | 0.00 | -1.03 |
| R2 | sched3_t6 | 0.00 | -1.00 |
| R2 | sched3_t7 | 0.00 | -1.07 |
| R2 | sched3_t8 | 0.00 | -0.85 |
| R2 | sched3_t9 | 0.00 | -1.14 |
| R4det | ppo_g13_s3 | 0.00 | -0.36 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -0.21 |
| R4det | ppo_g13_s4 | 0.00 | -0.33 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -0.49 |
| R4det | ppo_g13_s5 | 0.00 | -0.81 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -0.95 |
| PRin | prin_ppo_g13_s3 | 0.00 | -0.41 |
| PRin | prin_ppo_g13_s4 | 0.00 | -0.29 |
| PRin | prin_ppo_g13_s5 | 0.00 | -0.93 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -0.29 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -0.43 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -0.72 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -0.49 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -0.38 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -0.90 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -0.37 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -0.49 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -0.81 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -0.55 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -0.65 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -0.69 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -0.43 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -0.24 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -0.84 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -0.40 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -0.51 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -0.92 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.29 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.35 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -1.34 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -0.41 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -0.45 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -1.04 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -0.30 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -0.44 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -0.97 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.07* |
| schedule_tuned | - | +0.22* |
| schedule_replay | ppo_g13 | +0.85* / +0.81* / +0.21* |
| discovery | ppo_g13 | +0.63* / +0.59* / -0.01 |
| feedback_det | ppo_g13 | +0.04 / +0.11 / +0.23 |
| feedback_sampled | ppo_g13 | +0.09 / -0.05 / +0.02 |
| noise | ppo_g13 | +0.10 / +0.01 / +0.07 |
| policy_mean | ppo_g13 | -0.03 / -0.10* / -0.08* |
| beyond_mean | ppo_g13 | +0.93* / +1.02* / +0.53* |
| vs_bar_det | ppo_g13 | +0.67* / +0.70* / +0.22 |
| vs_bar_sampled | ppo_g13 | +0.82* / +0.54* / +0.08 |
| vs_best10_det | ppo_g13 | +0.67* / +0.70* / +0.22 |
| total_det | ppo_g13 | +0.97* / +1.00* / +0.52* |
| partial_in_det | ppo_g13 | +0.04 / -0.04 / +0.12 |
| partial_rs_det | ppo_g13 | +0.01 / +0.16 / -0.00 |
| partial_in_sampled | ppo_g13 | +0.27 / -0.12 / -0.05 |
| partial_rs_sampled | ppo_g13 | +0.22 / -0.25 / -0.11 |
| vs_schedule_det | ppo_g13 | +0.67* / +0.70* / +0.22 |
| vs_schedule_sampled | ppo_g13 | +0.82* / +0.54* / +0.08 |
| event_clock | ppo_g13 | +0.01 / -0.06 / +0.13 |
| feedback_event_det | ppo_g13 | +0.03 / +0.18 / +0.10 |
| partial_in_event_det | ppo_g13 | -0.08 / +0.10 / -0.09 |
| partial_rs_event_det | ppo_g13 | +0.19 / +0.31 / -0.12 |

## ues13_cec22_f08_d20 (CEC22-HF06), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -1.36 |
| R1 | static | 0.00 | -1.11 |
| R1 | static_t1 | 0.00 | -1.25 |
| R1 | static_t2 | 0.00 | -1.08 |
| R1 | static_t3 | 0.00 | -1.20 |
| R1 | static_t4 | 0.00 | -1.21 |
| R1 | static_t5 | 0.00 | -1.20 |
| R1 | static_t6 | 0.00 | -1.16 |
| R1 | static_t7 | 0.00 | -0.94 |
| R1 | static_t8 | 0.00 | -1.11 |
| R1 | static_t9 | 0.00 | -1.20 |
| R2 | sched3 | 0.00 | -1.11 |
| R2 | sched3_t1 | 0.00 | -1.22 |
| R2 | sched3_t2 | 0.00 | -0.76 |
| R2 | sched3_t3 | 0.00 | -0.76 |
| R2 | sched3_t4 | 0.00 | -1.21 |
| R2 | sched3_t5 | 0.00 | -0.72 |
| R2 | sched3_t6 | 0.00 | -0.93 |
| R2 | sched3_t7 | 0.00 | -0.93 |
| R2 | sched3_t8 | 0.00 | -0.93 |
| R2 | sched3_t9 | 0.00 | -0.90 |
| R4det | ppo_g13_s3 | 0.00 | -0.45 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -0.51 |
| R4det | ppo_g13_s4 | 0.00 | -0.51 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -0.50 |
| R4det | ppo_g13_s5 | 0.00 | -0.72 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -0.81 |
| PRin | prin_ppo_g13_s3 | 0.00 | -0.39 |
| PRin | prin_ppo_g13_s4 | 0.00 | -0.42 |
| PRin | prin_ppo_g13_s5 | 0.00 | -0.84 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -0.33 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -0.50 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -0.87 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -0.43 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -0.53 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -0.90 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -0.49 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -0.41 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -0.90 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -0.44 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -0.56 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -0.73 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -0.33 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -0.52 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -0.85 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -0.62 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -0.64 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -0.93 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -1.24 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -1.36 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -1.30 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -0.54 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -0.64 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -0.93 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -0.59 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -0.36 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -0.83 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.25* |
| schedule_tuned | - | +0.40* |
| schedule_replay | ppo_g13 | +0.57* / +0.47* / +0.19* |
| discovery | ppo_g13 | +0.18 / +0.07 / -0.21 |
| feedback_det | ppo_g13 | +0.08 / +0.13 / +0.21 |
| feedback_sampled | ppo_g13 | +0.07 / -0.14 / +0.02 |
| noise | ppo_g13 | -0.05 / +0.28* / +0.10 |
| policy_mean | ppo_g13 | -0.13* / -0.25* / -0.19* |
| beyond_mean | ppo_g13 | +0.79* / +0.85* / +0.59* |
| vs_bar_det | ppo_g13 | +0.26* / +0.21 / -0.00 |
| vs_bar_sampled | ppo_g13 | +0.20 / +0.21 / -0.09 |
| vs_best10_det | ppo_g13 | +0.26* / +0.21 / -0.00 |
| total_det | ppo_g13 | +0.91* / +0.85* / +0.65* |
| partial_in_det | ppo_g13 | -0.06 / -0.09 / +0.13 |
| partial_rs_det | ppo_g13 | +0.03 / -0.09 / +0.18* |
| partial_in_sampled | ppo_g13 | -0.08 / +0.03 / +0.10 |
| partial_rs_sampled | ppo_g13 | -0.19* / +0.02 / +0.04 |
| vs_schedule_det | ppo_g13 | +0.26* / +0.21 / -0.00 |
| vs_schedule_sampled | ppo_g13 | +0.20 / +0.21 / -0.09 |
| event_clock | ppo_g13 | -0.08 / -0.00 / -0.00 |
| feedback_event_det | ppo_g13 | +0.16 / +0.14 / +0.21* |
| partial_in_event_det | ppo_g13 | -0.12 / -0.01 / +0.15 |
| partial_rs_event_det | ppo_g13 | -0.01 / +0.05 / +0.02 |

## ues13_cec22_f09_d20 (CEC22-CF01), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.26 |
| R1 | static | 0.00 | -2.26 |
| R1 | static_t1 | 0.00 | -2.26 |
| R1 | static_t2 | 0.00 | -2.26 |
| R1 | static_t3 | 0.00 | -2.26 |
| R1 | static_t4 | 0.00 | -2.26 |
| R1 | static_t5 | 0.00 | -2.26 |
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
| R4det | ppo_g13_s3 | 0.00 | -2.26 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -2.26 |
| R4det | ppo_g13_s4 | 0.00 | -2.26 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -2.26 |
| R4det | ppo_g13_s5 | 0.00 | -2.26 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -2.26 |
| PRin | prin_ppo_g13_s3 | 0.00 | -2.26 |
| PRin | prin_ppo_g13_s4 | 0.00 | -2.26 |
| PRin | prin_ppo_g13_s5 | 0.00 | -2.26 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -2.26 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -2.26 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -2.26 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -2.26 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -2.26 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -2.26 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.26 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -2.26 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -2.26 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.26 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -2.26 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -2.26 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -2.26 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -2.26 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -2.26 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.26 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -2.26 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -2.26 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.26 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -2.26 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.26 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.26 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -2.26 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -2.26 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -2.26 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -2.26 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -2.26 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.00 |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g13 | -0.00 / -0.00 / -0.00 |
| discovery | ppo_g13 | -0.00 / -0.00 / -0.00 |
| feedback_det | ppo_g13 | -0.00 / +0.00 / +0.00 |
| feedback_sampled | ppo_g13 | +0.00 / +0.00 / +0.00 |
| noise | ppo_g13 | -0.00 / +0.00 / +0.00 |
| policy_mean | ppo_g13 | -0.00 / -0.00 / -0.00 |
| beyond_mean | ppo_g13 | -0.00 / -0.00 / +0.00 |
| vs_bar_det | ppo_g13 | -0.00 / -0.00 / -0.00 |
| vs_bar_sampled | ppo_g13 | -0.00 / -0.00 / -0.00 |
| vs_best10_det | ppo_g13 | -0.00 / -0.00 / -0.00 |
| total_det | ppo_g13 | -0.00 / +0.00 / +0.00 |
| partial_in_det | ppo_g13 | +0.00 / -0.00 / -0.00 |
| partial_rs_det | ppo_g13 | -0.00 / +0.00 / +0.00 |
| partial_in_sampled | ppo_g13 | +0.00 / +0.00 / +0.00 |
| partial_rs_sampled | ppo_g13 | +0.00 / +0.00 / +0.00 |
| vs_schedule_det | ppo_g13 | -0.00 / -0.00 / -0.00 |
| vs_schedule_sampled | ppo_g13 | -0.00 / -0.00 / -0.00 |
| event_clock | ppo_g13 | -0.00 / +0.00 / +0.00 |
| feedback_event_det | ppo_g13 | -0.00 / +0.00 / -0.00 |
| partial_in_event_det | ppo_g13 | +0.00 / -0.00 / +0.00 |
| partial_rs_event_det | ppo_g13 | -0.00 / +0.00 / -0.00 |

## ues13_cec22_f09_d20 (CEC22-CF01), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.32 |
| R1 | static | 0.00 | -2.32 |
| R1 | static_t1 | 0.00 | -2.32 |
| R1 | static_t2 | 0.00 | -2.32 |
| R1 | static_t3 | 0.00 | -2.32 |
| R1 | static_t4 | 0.00 | -2.32 |
| R1 | static_t5 | 0.00 | -2.31 |
| R1 | static_t6 | 0.00 | -2.32 |
| R1 | static_t7 | 0.00 | -2.32 |
| R1 | static_t8 | 0.00 | -2.32 |
| R1 | static_t9 | 0.00 | -2.32 |
| R2 | sched3 | 0.00 | -2.32 |
| R2 | sched3_t1 | 0.00 | -2.32 |
| R2 | sched3_t2 | 0.00 | -2.31 |
| R2 | sched3_t3 | 0.00 | -2.32 |
| R2 | sched3_t4 | 0.00 | -2.32 |
| R2 | sched3_t5 | 0.00 | -2.32 |
| R2 | sched3_t6 | 0.00 | -2.31 |
| R2 | sched3_t7 | 0.00 | -2.32 |
| R2 | sched3_t8 | 0.00 | -2.32 |
| R2 | sched3_t9 | 0.00 | -2.32 |
| R4det | ppo_g13_s3 | 0.00 | -2.32 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -2.32 |
| R4det | ppo_g13_s4 | 0.00 | -2.32 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -2.32 |
| R4det | ppo_g13_s5 | 0.00 | -2.32 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -2.32 |
| PRin | prin_ppo_g13_s3 | 0.00 | -2.32 |
| PRin | prin_ppo_g13_s4 | 0.00 | -2.32 |
| PRin | prin_ppo_g13_s5 | 0.00 | -2.32 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -2.32 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -2.32 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -2.32 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -2.32 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -2.32 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -2.32 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.32 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -2.32 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -2.32 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.32 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -2.31 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -2.32 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -2.32 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -2.32 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -2.32 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.32 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -2.32 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -2.32 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.32 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -2.32 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.32 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.32 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -2.32 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -2.32 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -2.32 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -2.32 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -2.32 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.01 |
| schedule_tuned | - | -0.00 |
| schedule_replay | ppo_g13 | -0.01 / -0.01 / -0.01 |
| discovery | ppo_g13 | -0.00 / -0.00 / -0.00 |
| feedback_det | ppo_g13 | -0.00 / +0.00 / +0.00 |
| feedback_sampled | ppo_g13 | -0.00 / +0.00 / +0.00 |
| noise | ppo_g13 | -0.00 / +0.00 / +0.00 |
| policy_mean | ppo_g13 | -0.01 / -0.01 / -0.01 |
| beyond_mean | ppo_g13 | -0.00 / +0.00 / +0.00 |
| vs_bar_det | ppo_g13 | -0.01 / -0.01 / -0.01 |
| vs_bar_sampled | ppo_g13 | -0.01 / -0.00 / -0.01 |
| vs_best10_det | ppo_g13 | -0.01 / -0.01 / -0.01 |
| total_det | ppo_g13 | -0.00 / +0.00 / +0.00 |
| partial_in_det | ppo_g13 | -0.00 / -0.00 / -0.00 |
| partial_rs_det | ppo_g13 | -0.00 / -0.00 / +0.00 |
| partial_in_sampled | ppo_g13 | +0.00 / +0.00 / -0.00 |
| partial_rs_sampled | ppo_g13 | -0.00 / +0.00 / +0.00 |
| vs_schedule_det | ppo_g13 | -0.00 / -0.00 / -0.00 |
| vs_schedule_sampled | ppo_g13 | -0.00 / +0.00 / -0.00 |
| event_clock | ppo_g13 | +0.00 / +0.00 / +0.00 |
| feedback_event_det | ppo_g13 | -0.00 / -0.00 / -0.00 |
| partial_in_event_det | ppo_g13 | +0.00 / -0.00 / -0.00 |
| partial_rs_event_det | ppo_g13 | -0.00 / -0.00 / +0.00 |

## ues13_cec22_f10_d20 (CEC22-CF02), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.12 |
| R1 | static | 0.00 | -2.01 |
| R1 | static_t1 | 0.00 | -2.00 |
| R1 | static_t2 | 0.00 | -2.00 |
| R1 | static_t3 | 0.00 | -2.04 |
| R1 | static_t4 | 0.00 | -2.00 |
| R1 | static_t5 | 0.00 | -2.01 |
| R1 | static_t6 | 0.00 | -2.06 |
| R1 | static_t7 | 0.00 | -2.07 |
| R1 | static_t8 | 0.00 | -2.07 |
| R1 | static_t9 | 0.00 | -2.07 |
| R2 | sched3 | 0.00 | -2.06 |
| R2 | sched3_t1 | 0.00 | -2.01 |
| R2 | sched3_t2 | 0.00 | -2.00 |
| R2 | sched3_t3 | 0.00 | -2.04 |
| R2 | sched3_t4 | 0.00 | -2.00 |
| R2 | sched3_t5 | 0.00 | -2.01 |
| R2 | sched3_t6 | 0.00 | -2.07 |
| R2 | sched3_t7 | 0.00 | -2.07 |
| R2 | sched3_t8 | 0.00 | -2.05 |
| R2 | sched3_t9 | 0.00 | -2.04 |
| R4det | ppo_g13_s3 | 0.00 | -2.01 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -2.00 |
| R4det | ppo_g13_s4 | 0.00 | -2.01 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -2.00 |
| R4det | ppo_g13_s5 | 0.00 | -2.00 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -2.00 |
| PRin | prin_ppo_g13_s3 | 0.00 | -2.00 |
| PRin | prin_ppo_g13_s4 | 0.00 | -2.00 |
| PRin | prin_ppo_g13_s5 | 0.00 | -2.00 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -2.00 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -2.01 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -2.00 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -2.01 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -2.00 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -2.00 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.00 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -2.01 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -2.00 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.00 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -2.01 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -2.00 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -2.00 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -2.00 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -2.00 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.00 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -2.01 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -2.00 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.01 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -2.02 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.08 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.00 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -2.02 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -2.00 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -2.01 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -2.01 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -2.00 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.07* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g13 | +0.04* / +0.02 / +0.04* |
| discovery | ppo_g13 | +0.04* / +0.02 / +0.04* |
| feedback_det | ppo_g13 | -0.01* / +0.01 / +0.00 |
| feedback_sampled | ppo_g13 | +0.01 / +0.01 / +0.00 |
| noise | ppo_g13 | -0.01 / +0.02 / -0.00 |
| policy_mean | ppo_g13 | +0.03 / +0.02 / -0.04* |
| beyond_mean | ppo_g13 | +0.01 / +0.01 / +0.08* |
| vs_bar_det | ppo_g13 | +0.04* / +0.03* / +0.04* |
| vs_bar_sampled | ppo_g13 | +0.04* / +0.04* / +0.04* |
| vs_best10_det | ppo_g13 | +0.04* / +0.04 / +0.05* |
| total_det | ppo_g13 | +0.11* / +0.10* / +0.11* |
| partial_in_det | ppo_g13 | -0.01 / -0.01 / +0.00 |
| partial_rs_det | ppo_g13 | -0.01* / -0.01 / -0.00 |
| partial_in_sampled | ppo_g13 | +0.01 / +0.00 / -0.00 |
| partial_rs_sampled | ppo_g13 | +0.00 / +0.00 / +0.00 |
| vs_schedule_det | ppo_g13 | +0.04* / +0.03* / +0.04* |
| vs_schedule_sampled | ppo_g13 | +0.04* / +0.04* / +0.04* |
| event_clock | ppo_g13 | -0.00 / +0.02 / +0.00 |
| feedback_event_det | ppo_g13 | -0.01 / -0.01 / -0.00 |
| partial_in_event_det | ppo_g13 | -0.01 / -0.00 / +0.00 |
| partial_rs_event_det | ppo_g13 | -0.01 / -0.01 / +0.00 |

## ues13_cec22_f10_d20 (CEC22-CF02), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.51 |
| R1 | static | 0.00 | -2.15 |
| R1 | static_t1 | 0.00 | -2.14 |
| R1 | static_t2 | 0.00 | -2.15 |
| R1 | static_t3 | 0.00 | -2.09 |
| R1 | static_t4 | 0.00 | -2.12 |
| R1 | static_t5 | 0.00 | -2.15 |
| R1 | static_t6 | 0.00 | -2.11 |
| R1 | static_t7 | 0.00 | -2.15 |
| R1 | static_t8 | 0.00 | -2.07 |
| R1 | static_t9 | 0.00 | -2.13 |
| R2 | sched3 | 0.00 | -2.13 |
| R2 | sched3_t1 | 0.00 | -2.15 |
| R2 | sched3_t2 | 0.00 | -2.15 |
| R2 | sched3_t3 | 0.00 | -2.09 |
| R2 | sched3_t4 | 0.00 | -2.09 |
| R2 | sched3_t5 | 0.00 | -2.11 |
| R2 | sched3_t6 | 0.00 | -2.11 |
| R2 | sched3_t7 | 0.00 | -2.15 |
| R2 | sched3_t8 | 0.00 | -2.00 |
| R2 | sched3_t9 | 0.00 | -2.13 |
| R4det | ppo_g13_s3 | 0.00 | -2.12 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -2.15 |
| R4det | ppo_g13_s4 | 0.00 | -2.14 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -2.12 |
| R4det | ppo_g13_s5 | 0.00 | -2.08 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -2.14 |
| PRin | prin_ppo_g13_s3 | 0.00 | -2.16 |
| PRin | prin_ppo_g13_s4 | 0.00 | -2.12 |
| PRin | prin_ppo_g13_s5 | 0.00 | -2.13 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -2.16 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -2.13 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -2.12 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -2.16 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -2.12 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -2.13 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.14 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -2.13 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -2.12 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.11 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -2.12 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -2.15 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -2.15 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -2.13 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -2.12 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.15 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -2.12 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -2.15 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.17 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -2.14 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.31 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.14 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -2.16 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -2.13 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -2.15 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -2.15 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -2.14 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.42* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g13 | -0.05 / -0.06* / -0.03 |
| discovery | ppo_g13 | -0.05 / -0.06* / -0.03 |
| feedback_det | ppo_g13 | +0.02 / +0.02 / +0.04* |
| feedback_sampled | ppo_g13 | +0.00 / +0.03* / +0.01 |
| noise | ppo_g13 | -0.01 / +0.01 / -0.01 |
| policy_mean | ppo_g13 | -0.08* / -0.04 / -0.22* |
| beyond_mean | ppo_g13 | +0.05* / +0.00 / +0.23* |
| vs_bar_det | ppo_g13 | -0.03 / -0.04 / +0.01 |
| vs_bar_sampled | ppo_g13 | -0.06 / -0.03 / -0.04 |
| vs_best10_det | ppo_g13 | -0.12* / -0.13* / -0.08 |
| total_det | ppo_g13 | +0.39* / +0.38* / +0.43* |
| partial_in_det | ppo_g13 | +0.04 / -0.01 / +0.05* |
| partial_rs_det | ppo_g13 | +0.02 / -0.01 / +0.04* |
| partial_in_sampled | ppo_g13 | +0.01 / -0.01 / -0.00 |
| partial_rs_sampled | ppo_g13 | +0.00 / +0.01 / -0.01 |
| vs_schedule_det | ppo_g13 | -0.03 / -0.04 / +0.01 |
| vs_schedule_sampled | ppo_g13 | -0.06 / -0.03 / -0.04 |
| event_clock | ppo_g13 | -0.00 / +0.04 / -0.02 |
| feedback_event_det | ppo_g13 | +0.03 / -0.02 / +0.06* |
| partial_in_event_det | ppo_g13 | +0.04 / -0.00 / +0.03* |
| partial_rs_event_det | ppo_g13 | -0.01 / -0.02 / +0.07* |

## ues13_cec22_f11_d20 (CEC22-CF06), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.05 | -2.01 |
| R1 | static | 0.05 | -2.01 |
| R1 | static_t1 | 0.05 | -2.00 |
| R1 | static_t2 | 0.02 | -2.11 |
| R1 | static_t3 | 0.05 | -2.01 |
| R1 | static_t4 | 0.05 | -2.00 |
| R1 | static_t5 | 0.03 | -2.08 |
| R1 | static_t6 | 0.05 | -1.98 |
| R1 | static_t7 | 0.05 | -2.01 |
| R1 | static_t8 | 0.05 | -1.98 |
| R1 | static_t9 | 0.05 | -2.01 |
| R2 | sched3 | 0.05 | -2.01 |
| R2 | sched3_t1 | 0.05 | -1.99 |
| R2 | sched3_t2 | 0.07 | -1.78 |
| R2 | sched3_t3 | 0.18 | -0.56 |
| R2 | sched3_t4 | 0.07 | -1.77 |
| R2 | sched3_t5 | 0.05 | -2.01 |
| R2 | sched3_t6 | 0.05 | -1.96 |
| R2 | sched3_t7 | 0.00 | -2.20 |
| R2 | sched3_t8 | 0.05 | -1.96 |
| R2 | sched3_t9 | 0.05 | -1.90 |
| R4det | ppo_g13_s3 | 0.05 | -1.98 |
| R4sampled | ppo_g13_s3_stoch | 0.05 | -1.98 |
| R4det | ppo_g13_s4 | 0.05 | -2.01 |
| R4sampled | ppo_g13_s4_stoch | 0.05 | -2.01 |
| R4det | ppo_g13_s5 | 0.05 | -1.86 |
| R4sampled | ppo_g13_s5_stoch | 0.03 | -2.03 |
| PRin | prin_ppo_g13_s3 | 0.05 | -1.98 |
| PRin | prin_ppo_g13_s4 | 0.05 | -2.01 |
| PRin | prin_ppo_g13_s5 | 0.05 | -1.96 |
| PRinev | prinev_ppo_g13_s3 | 0.05 | -1.98 |
| PRinev | prinev_ppo_g13_s4 | 0.05 | -2.01 |
| PRinev | prinev_ppo_g13_s5 | 0.07 | -1.78 |
| PRinyk | prinyk_ppo_g13_s3 | 0.05 | -1.99 |
| PRinyk | prinyk_ppo_g13_s4 | 0.05 | -2.01 |
| PRinyk | prinyk_ppo_g13_s5 | 0.03 | -2.01 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.04 |
| PRrs | prrs_ppo_g13_s4 | 0.05 | -2.01 |
| PRrs | prrs_ppo_g13_s5 | 0.03 | -1.99 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.16 |
| PRrsev | prrsev_ppo_g13_s4 | 0.05 | -2.01 |
| PRrsev | prrsev_ppo_g13_s5 | 0.03 | -2.04 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.05 | -1.98 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.05 | -2.01 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.07 | -1.76 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.20 |
| R3ev | rpev_ppo_g13_s4 | 0.05 | -2.01 |
| R3ev | rpev_ppo_g13_s5 | 0.05 | -1.96 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.04 |
| R1p | rpmean_ppo_g13_s4 | 0.03 | -2.01 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.19 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.19 |
| R3a | rpmed_ppo_g13_s4 | 0.05 | -2.01 |
| R3a | rpmed_ppo_g13_s5 | 0.05 | -1.96 |
| R3b | rpyoke_ppo_g13_s3 | 0.03 | -2.06 |
| R3b | rpyoke_ppo_g13_s4 | 0.05 | -2.01 |
| R3b | rpyoke_ppo_g13_s5 | 0.07 | -1.71 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | -0.09 |
| schedule_tuned | - | +0.33 |
| schedule_replay | ppo_g13 | -0.08* / +0.09 / +0.15 |
| discovery | ppo_g13 | -0.41* / -0.23* / -0.18* |
| feedback_det | ppo_g13 | +0.21 / -0.00 / +0.10 |
| feedback_sampled | ppo_g13 | +0.08 / +0.00 / -0.33* |
| noise | ppo_g13 | +0.13 / -0.00 / +0.25 |
| policy_mean | ppo_g13 | +0.07 / +0.09 / -0.08* |
| beyond_mean | ppo_g13 | +0.05* / +0.00 / +0.33* |
| vs_bar_det | ppo_g13 | -0.20* / -0.23* / -0.08 |
| vs_bar_sampled | ppo_g13 | -0.21* / -0.23* / -0.25* |
| vs_best10_det | ppo_g13 | -0.20* / -0.23* / -0.08 |
| total_det | ppo_g13 | +0.03* / +0.00 / +0.15 |
| partial_in_det | ppo_g13 | -0.01 / +0.00 / +0.10 |
| partial_rs_det | ppo_g13 | +0.06 / -0.00 / +0.14 |
| partial_in_sampled | ppo_g13 | +0.00 / +0.00 / -0.02 |
| partial_rs_sampled | ppo_g13 | -0.01 / +0.00 / -0.27* |
| vs_schedule_det | ppo_g13 | -0.20* / -0.23* / -0.08 |
| vs_schedule_sampled | ppo_g13 | -0.21* / -0.23* / -0.25* |
| event_clock | ppo_g13 | -0.01* / -0.00 / -0.00 |
| feedback_event_det | ppo_g13 | +0.22 / +0.00 / +0.10 |
| partial_in_event_det | ppo_g13 | -0.00 / -0.00 / -0.08 |
| partial_rs_event_det | ppo_g13 | +0.18 / +0.00 / +0.18* |

## ues13_cec22_f11_d20 (CEC22-CF06), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.26 | 0.18 |
| R1 | static | 0.26 | 0.18 |
| R1 | static_t1 | 0.27 | 0.45 |
| R1 | static_t2 | 0.25 | 0.48 |
| R1 | static_t3 | 0.27 | 0.29 |
| R1 | static_t4 | 0.31 | 0.71 |
| R1 | static_t5 | 0.28 | 0.54 |
| R1 | static_t6 | 0.26 | 0.36 |
| R1 | static_t7 | 0.26 | 0.18 |
| R1 | static_t8 | 0.27 | 0.50 |
| R1 | static_t9 | 0.26 | 0.18 |
| R2 | sched3 | 0.26 | 0.18 |
| R2 | sched3_t1 | 0.29 | 0.54 |
| R2 | sched3_t2 | 0.38 | 1.50 |
| R2 | sched3_t3 | 0.39 | 1.59 |
| R2 | sched3_t4 | 0.29 | 0.65 |
| R2 | sched3_t5 | 0.30 | 0.64 |
| R2 | sched3_t6 | 0.29 | 0.57 |
| R2 | sched3_t7 | 0.26 | 0.54 |
| R2 | sched3_t8 | 0.31 | 0.80 |
| R2 | sched3_t9 | 0.36 | 1.45 |
| R4det | ppo_g13_s3 | 0.31 | 0.77 |
| R4sampled | ppo_g13_s3_stoch | 0.33 | 0.97 |
| R4det | ppo_g13_s4 | 0.26 | 0.18 |
| R4sampled | ppo_g13_s4_stoch | 0.26 | 0.18 |
| R4det | ppo_g13_s5 | 0.34 | 1.15 |
| R4sampled | ppo_g13_s5_stoch | 0.26 | 0.40 |
| PRin | prin_ppo_g13_s3 | 0.32 | 0.97 |
| PRin | prin_ppo_g13_s4 | 0.26 | 0.18 |
| PRin | prin_ppo_g13_s5 | 0.32 | 1.00 |
| PRinev | prinev_ppo_g13_s3 | 0.31 | 0.85 |
| PRinev | prinev_ppo_g13_s4 | 0.26 | 0.18 |
| PRinev | prinev_ppo_g13_s5 | 0.31 | 0.87 |
| PRinyk | prinyk_ppo_g13_s3 | 0.30 | 0.65 |
| PRinyk | prinyk_ppo_g13_s4 | 0.26 | 0.18 |
| PRinyk | prinyk_ppo_g13_s5 | 0.31 | 0.76 |
| PRrs | prrs_ppo_g13_s3 | 0.26 | 0.55 |
| PRrs | prrs_ppo_g13_s4 | 0.26 | 0.18 |
| PRrs | prrs_ppo_g13_s5 | 0.27 | 0.58 |
| PRrsev | prrsev_ppo_g13_s3 | 0.26 | 0.66 |
| PRrsev | prrsev_ppo_g13_s4 | 0.26 | 0.18 |
| PRrsev | prrsev_ppo_g13_s5 | 0.27 | 0.55 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.29 | 0.67 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.26 | 0.18 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.26 | 0.39 |
| R3ev | rpev_ppo_g13_s3 | 0.23 | 0.43 |
| R3ev | rpev_ppo_g13_s4 | 0.26 | 0.18 |
| R3ev | rpev_ppo_g13_s5 | 0.27 | 0.66 |
| R1p | rpmean_ppo_g13_s3 | 0.10 | 0.41 |
| R1p | rpmean_ppo_g13_s4 | 0.22 | 0.17 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -0.75 |
| R3a | rpmed_ppo_g13_s3 | 0.21 | 0.23 |
| R3a | rpmed_ppo_g13_s4 | 0.26 | 0.18 |
| R3a | rpmed_ppo_g13_s5 | 0.27 | 0.57 |
| R3b | rpyoke_ppo_g13_s3 | 0.30 | 0.88 |
| R3b | rpyoke_ppo_g13_s4 | 0.26 | 0.18 |
| R3b | rpyoke_ppo_g13_s5 | 0.29 | 0.64 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.30 |
| schedule_tuned | - | +1.03* |
| schedule_replay | ppo_g13 | -0.25* / -0.30 / +0.10 |
| discovery | ppo_g13 | -1.27* / -1.33* / -0.93* |
| feedback_det | ppo_g13 | +0.54* / +0.00 / +0.57* |
| feedback_sampled | ppo_g13 | +0.10 / +0.00 / -0.25 |
| noise | ppo_g13 | +0.65* / -0.00 / +0.07 |
| policy_mean | ppo_g13 | -0.07 / -0.31 / -1.22* |
| beyond_mean | ppo_g13 | +0.36* / +0.01* / +1.89* |
| vs_bar_det | ppo_g13 | -0.73 / -1.32* / -0.36 |
| vs_bar_sampled | ppo_g13 | -0.53 / -1.33* / -1.11* |
| vs_best10_det | ppo_g13 | -0.73 / -1.32* / -0.36 |
| total_det | ppo_g13 | +0.60* / +0.00 / +0.97* |
| partial_in_det | ppo_g13 | -0.20 / +0.00 / +0.15 |
| partial_rs_det | ppo_g13 | +0.22 / +0.00 / +0.56* |
| partial_in_sampled | ppo_g13 | +0.32 / +0.00 / -0.37 |
| partial_rs_sampled | ppo_g13 | +0.30* / +0.00 / +0.00 |
| vs_schedule_det | ppo_g13 | -0.73 / -1.32* / -0.36 |
| vs_schedule_sampled | ppo_g13 | -0.53 / -1.33* / -1.11* |
| event_clock | ppo_g13 | +0.20 / -0.00 / +0.09 |
| feedback_event_det | ppo_g13 | +0.34 / +0.00 / +0.49* |
| partial_in_event_det | ppo_g13 | -0.07 / +0.00 / +0.28 |
| partial_rs_event_det | ppo_g13 | +0.11 / +0.00 / +0.59* |

## ues13_cec22_f12_d20 (CEC22-CF07), confirmation

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.41 |
| R1 | static | 0.00 | -2.38 |
| R1 | static_t1 | 0.00 | -2.37 |
| R1 | static_t2 | 0.00 | -2.37 |
| R1 | static_t3 | 0.00 | -2.37 |
| R1 | static_t4 | 0.00 | -2.38 |
| R1 | static_t5 | 0.00 | -2.37 |
| R1 | static_t6 | 0.00 | -2.37 |
| R1 | static_t7 | 0.00 | -2.38 |
| R1 | static_t8 | 0.00 | -2.38 |
| R1 | static_t9 | 0.00 | -2.38 |
| R2 | sched3 | 0.00 | -2.38 |
| R2 | sched3_t1 | 0.00 | -2.37 |
| R2 | sched3_t2 | 0.00 | -2.38 |
| R2 | sched3_t3 | 0.00 | -2.38 |
| R2 | sched3_t4 | 0.00 | -2.38 |
| R2 | sched3_t5 | 0.00 | -2.37 |
| R2 | sched3_t6 | 0.00 | -2.37 |
| R2 | sched3_t7 | 0.00 | -2.38 |
| R2 | sched3_t8 | 0.00 | -2.38 |
| R2 | sched3_t9 | 0.00 | -2.37 |
| R4det | ppo_g13_s3 | 0.00 | -2.38 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -2.38 |
| R4det | ppo_g13_s4 | 0.00 | -2.38 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -2.38 |
| R4det | ppo_g13_s5 | 0.00 | -2.37 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -2.37 |
| PRin | prin_ppo_g13_s3 | 0.00 | -2.38 |
| PRin | prin_ppo_g13_s4 | 0.00 | -2.38 |
| PRin | prin_ppo_g13_s5 | 0.00 | -2.38 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -2.38 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -2.38 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -2.37 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -2.38 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -2.38 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -2.37 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.38 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -2.38 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -2.37 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.38 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -2.38 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -2.37 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -2.38 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -2.37 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -2.37 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.38 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -2.37 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -2.37 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.38 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -2.47 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.39 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.38 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -2.37 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -2.37 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -2.38 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -2.38 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -2.38 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.03* |
| schedule_tuned | - | -0.00 |
| schedule_replay | ppo_g13 | -0.00 / +0.00 / +0.00 |
| discovery | ppo_g13 | -0.00 / +0.00 / +0.00 |
| feedback_det | ppo_g13 | +0.00 / -0.00* / -0.00 |
| feedback_sampled | ppo_g13 | +0.00 / +0.00 / +0.00 |
| noise | ppo_g13 | +0.00 / -0.00 / -0.00 |
| policy_mean | ppo_g13 | -0.00* / -0.10* / -0.01* |
| beyond_mean | ppo_g13 | +0.00* / +0.09* / +0.01* |
| vs_bar_det | ppo_g13 | -0.00 / -0.00 / +0.00 |
| vs_bar_sampled | ppo_g13 | -0.00 / +0.00 / +0.00 |
| vs_best10_det | ppo_g13 | -0.00 / -0.00 / +0.00 |
| total_det | ppo_g13 | +0.03* / +0.03* / +0.03* |
| partial_in_det | ppo_g13 | +0.00 / -0.00 / +0.00 |
| partial_rs_det | ppo_g13 | +0.00 / -0.00 / -0.00 |
| partial_in_sampled | ppo_g13 | +0.00 / +0.00 / -0.00 |
| partial_rs_sampled | ppo_g13 | +0.00 / -0.00 / +0.00 |
| vs_schedule_det | ppo_g13 | -0.00 / -0.00 / +0.00 |
| vs_schedule_sampled | ppo_g13 | -0.00 / +0.00 / +0.00 |
| event_clock | ppo_g13 | +0.00 / -0.00 / -0.00 |
| feedback_event_det | ppo_g13 | +0.00 / -0.00* / -0.00 |
| partial_in_event_det | ppo_g13 | +0.00 / -0.00 / -0.00 |
| partial_rs_event_det | ppo_g13 | +0.00 / -0.00 / -0.00 |

## ues13_cec22_f12_d20 (CEC22-CF07), confirmation_regen

| rung | arm | success | mean R |
|---|---|---|---|
| R0 | default | 0.00 | -2.42 |
| R1 | static | 0.00 | -2.40 |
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
| R2 | sched3_t5 | 0.00 | -2.39 |
| R2 | sched3_t6 | 0.00 | -2.39 |
| R2 | sched3_t7 | 0.00 | -2.39 |
| R2 | sched3_t8 | 0.00 | -2.40 |
| R2 | sched3_t9 | 0.00 | -2.39 |
| R4det | ppo_g13_s3 | 0.00 | -2.39 |
| R4sampled | ppo_g13_s3_stoch | 0.00 | -2.39 |
| R4det | ppo_g13_s4 | 0.00 | -2.39 |
| R4sampled | ppo_g13_s4_stoch | 0.00 | -2.39 |
| R4det | ppo_g13_s5 | 0.00 | -2.39 |
| R4sampled | ppo_g13_s5_stoch | 0.00 | -2.39 |
| PRin | prin_ppo_g13_s3 | 0.00 | -2.39 |
| PRin | prin_ppo_g13_s4 | 0.00 | -2.39 |
| PRin | prin_ppo_g13_s5 | 0.00 | -2.39 |
| PRinev | prinev_ppo_g13_s3 | 0.00 | -2.39 |
| PRinev | prinev_ppo_g13_s4 | 0.00 | -2.39 |
| PRinev | prinev_ppo_g13_s5 | 0.00 | -2.40 |
| PRinyk | prinyk_ppo_g13_s3 | 0.00 | -2.39 |
| PRinyk | prinyk_ppo_g13_s4 | 0.00 | -2.39 |
| PRinyk | prinyk_ppo_g13_s5 | 0.00 | -2.39 |
| PRrs | prrs_ppo_g13_s3 | 0.00 | -2.39 |
| PRrs | prrs_ppo_g13_s4 | 0.00 | -2.39 |
| PRrs | prrs_ppo_g13_s5 | 0.00 | -2.39 |
| PRrsev | prrsev_ppo_g13_s3 | 0.00 | -2.39 |
| PRrsev | prrsev_ppo_g13_s4 | 0.00 | -2.39 |
| PRrsev | prrsev_ppo_g13_s5 | 0.00 | -2.39 |
| PRrsyk | prrsyk_ppo_g13_s3 | 0.00 | -2.39 |
| PRrsyk | prrsyk_ppo_g13_s4 | 0.00 | -2.39 |
| PRrsyk | prrsyk_ppo_g13_s5 | 0.00 | -2.39 |
| R3ev | rpev_ppo_g13_s3 | 0.00 | -2.39 |
| R3ev | rpev_ppo_g13_s4 | 0.00 | -2.39 |
| R3ev | rpev_ppo_g13_s5 | 0.00 | -2.39 |
| R1p | rpmean_ppo_g13_s3 | 0.00 | -2.40 |
| R1p | rpmean_ppo_g13_s4 | 0.00 | -2.47 |
| R1p | rpmean_ppo_g13_s5 | 0.00 | -2.40 |
| R3a | rpmed_ppo_g13_s3 | 0.00 | -2.40 |
| R3a | rpmed_ppo_g13_s4 | 0.00 | -2.39 |
| R3a | rpmed_ppo_g13_s5 | 0.00 | -2.39 |
| R3b | rpyoke_ppo_g13_s3 | 0.00 | -2.39 |
| R3b | rpyoke_ppo_g13_s4 | 0.00 | -2.39 |
| R3b | rpyoke_ppo_g13_s5 | 0.00 | -2.39 |

| comparison | recipe | dR per seed |
|---|---|---|
| configuration | - | +0.03* |
| schedule_tuned | - | +0.00 |
| schedule_replay | ppo_g13 | -0.01* / -0.01* / -0.00 |
| discovery | ppo_g13 | -0.01* / -0.01* / -0.00 |
| feedback_det | ppo_g13 | +0.00 / +0.00 / -0.00 |
| feedback_sampled | ppo_g13 | +0.00 / -0.00 / +0.00 |
| noise | ppo_g13 | +0.00 / +0.00 / -0.00 |
| policy_mean | ppo_g13 | -0.01* / -0.08* / -0.01* |
| beyond_mean | ppo_g13 | +0.01* / +0.08* / +0.01* |
| vs_bar_det | ppo_g13 | -0.00 / -0.00* / -0.00 |
| vs_bar_sampled | ppo_g13 | -0.00 / -0.00 / -0.00 |
| vs_best10_det | ppo_g13 | -0.00 / -0.00* / -0.00 |
| total_det | ppo_g13 | +0.03* / +0.03* / +0.03* |
| partial_in_det | ppo_g13 | -0.00 / +0.00 / +0.00 |
| partial_rs_det | ppo_g13 | +0.00 / -0.00 / +0.00 |
| partial_in_sampled | ppo_g13 | +0.00 / +0.00 / +0.00* |
| partial_rs_sampled | ppo_g13 | -0.00 / +0.00 / +0.00 |
| vs_schedule_det | ppo_g13 | -0.00 / -0.00* / -0.00 |
| vs_schedule_sampled | ppo_g13 | -0.00 / -0.00 / -0.00 |
| event_clock | ppo_g13 | +0.00 / +0.00 / -0.00 |
| feedback_event_det | ppo_g13 | +0.00 / +0.00 / -0.00 |
| partial_in_event_det | ppo_g13 | -0.00 / -0.00 / +0.01* |
| partial_rs_event_det | ppo_g13 | +0.00 / +0.00 / +0.00 |

