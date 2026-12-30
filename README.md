# Fitness tracker — wearable-signal feature engineering study

An exploratory exercise-recognition project using accelerometer/gyroscope-style time series. It contains preprocessing, visualization, outlier detection and feature-engineering notebooks/scripts. The training and prediction entry points are empty placeholders; there is no tested end-to-end model or reported recognition accuracy.

## What's here

- [Preprocessing notebook](src/scripts/data/data_preprocessing.ipynb)
- [Outlier methods](src/scripts/outlier_removal/)
- [Signal and temporal/frequency features](src/scripts/features/)
- [Signal-processing helpers](src/scripts/helper_f/)
- [Historical environment](environment.yml) and [requirements](requirements.txt)

Several feature classes are based on or credited to Hoogendoorn & Funk, *Machine Learning for the Quantified Self* (2017), and updates by Dave Ebbelaar (see the headers). They are retained as study material; the original source/license should be confirmed before redistribution or commercial reuse.

## Distinctive next experiment

Work with a consented or expressly reusable sensor dataset, synchronise and label sessions, then plot raw and filtered channels plus time/frequency features. Split whole workout sessions or participants before rolling-window extraction (never random overlapping windows across the train/test boundary). Build a simple classifier before comparing more complex sequence methods. No empirical results have been established here.

The [audit branch](https://github.com/Ape12b/fitness_tracker/tree/portfolio-audit-2026-12-31) corrects local filter/PCA helpers and adds synthetic signal tests. Current notebooks remain historical until rerun against the corrected feature pipeline.
