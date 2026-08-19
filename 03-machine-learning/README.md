# 03 - Machine Learning (Days 21-35)

This section focuses on practical supervised and unsupervised ML workflows.

## Material links from roadmap

- Days 21-28: [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- Day 29: [FastAPI Documentation](https://fastapi.tiangolo.com/)
- Days 31-35: [fast.ai Practical Deep Learning](https://course.fast.ai/Lessons/lesson3.html)

## Day-by-day breakdown

1. Day 21 - Train/Test Discipline

- Learn: data leakage and split strategies.
- Build: reusable train/validation/test splitting utility.
- Done when: split logic is deterministic and documented.

2. Day 22 - Decision Trees

- Learn: tree intuition and key hyperparameters.
- Build: tree model baseline with feature importance output.
- Done when: baseline metrics are stored.

3. Day 23 - Random Forests

- Learn: bagging and ensemble behavior.
- Build: random forest model and compare to tree baseline.
- Done when: comparison table includes gains and tradeoffs.

4. Day 24 - Gradient Boosting

- Learn: boosting intuition.
- Build: boosting model and evaluate against previous models.
- Done when: best-performing model is identified with evidence.

5. Day 25 - Evaluation Framework

- Learn: precision, recall, F1, ROC-AUC, calibration basics.
- Build: common evaluation function for all models.
- Done when: one command prints consistent metric report.

6. Day 26 - Feature Engineering

- Learn: categorical encoding and feature scaling.
- Build: engineered feature set and ablation checks.
- Done when: feature changes and their impact are logged.

7. Day 27 - Pipelines

- Learn: sklearn Pipeline and ColumnTransformer.
- Build: end-to-end preprocessing + model pipeline.
- Done when: training no longer depends on manual preprocessing steps.

8. Day 28 - Model Persistence

- Learn: joblib/pickle and versioning basics.
- Build: save/load utility for trained artifacts.
- Done when: loaded model reproduces inference result.

9. Day 29 - FastAPI Backend

- Learn: API schema design for prediction.
- Build: predict endpoint for model inference.
- Done when: local request returns valid prediction response.

10. Day 30 - Frontend Integration Pattern

- Learn: API contract and client-side consumption.
- Build: minimal client call example (script or frontend stub).
- Done when: round-trip request works end to end.

11. Day 31 - Project 2 Build

- Learn: packaging and deployment basics for model APIs.
- Build: ML Prediction API v1.
- Done when: readme includes setup and run steps.

12. Day 32 - K-Means

- Learn: clustering and inertia.
- Build: unsupervised clustering experiment.
- Done when: cluster plot and interpretation are saved.

13. Day 33 - PCA

- Learn: dimensionality reduction and explained variance.
- Build: PCA pipeline and 2D projection.
- Done when: before/after dimensional summary is documented.

14. Day 34 - ML from Scratch

- Learn: internals by implementing one small algorithm manually.
- Build: simplified regression or classification implementation.
- Done when: manual model output is compared with sklearn.

15. Day 35 - Review and Hardening

- Learn: error analysis and model debugging.
- Build: final cleanup and tests for Project 2.
- Done when: section is stable and reproducible.

## Milestone

- Project 2 complete and serving predictions through API
