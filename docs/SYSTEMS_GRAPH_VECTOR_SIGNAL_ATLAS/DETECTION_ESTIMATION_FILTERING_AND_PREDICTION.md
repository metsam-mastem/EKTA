# Detection, Estimation, Filtering and Prediction

## 1. Problem separation

- **Detection:** decide whether an event, target, pattern or signal is present.
- **Estimation:** infer an unknown parameter or state from data.
- **Filtering:** estimate current/past state using observations available up to the present.
- **Smoothing:** estimate past state using later observations as well.
- **Prediction/forecasting:** estimate future values or states.
- **Tracking:** recursively estimate evolving state and identity/trajectory.
- **Diagnosis:** infer a fault or hidden condition from symptoms and models.
- **Anomaly detection:** identify deviations from a defined baseline/model.

These tasks may share algorithms but have different loss functions, assumptions and evaluation criteria.

## 2. Detector families

Threshold and hysteresis; matched filter; energy detector; correlation detector; likelihood-ratio test; Neyman–Pearson and Bayesian detection; CFAR; change-point detection; template matching; feature/classifier-based detection. Metrics include probability of detection, false-alarm probability, precision/recall, ROC/PR curves, latency and operating point.

## 3. Estimator families

- Point: maximum likelihood, maximum a posteriori, least squares, weighted least squares.
- Interval: confidence intervals, credible intervals, prediction intervals.
- Recursive: alpha-beta, Kalman, extended Kalman, unscented Kalman, information filter.
- Nonlinear/non-Gaussian: particle filters, ensemble Kalman and variational methods.
- Batch: smoothing, bundle adjustment and offline parameter estimation.
- Robust: M-estimators, RANSAC and robust state estimation.
- Frequency/time: spectral and time-frequency estimators.

## 4. Kalman filter model

Linear state-space form:

x_k=F_k*x_(k-1)+B_k*u_k+w_k

z_k=H_k*x_k+v_k

where x is hidden state, z observation, w process noise and v measurement noise. The standard Kalman filter assumes linear dynamics and (for its classical optimality result) appropriate Gaussian noise/covariance assumptions. EKF linearizes; UKF propagates selected sigma points; particle filters represent distributions with weighted samples.

## 5. Filtering families

Low/high/band-pass, band-stop/notch; FIR/IIR; analog/digital; linear/nonlinear; causal/noncausal; adaptive; median; Wiener; Savitzky–Golay; complementary; matched; Kalman-family. Characterize passband/stopband, ripple, attenuation, phase/group delay, order, stability, quantization and transient response.

## 6. Prediction families

Persistence/baseline; moving average; exponential smoothing; AR/MA/ARIMA/SARIMA; state-space; regression; Gaussian processes; tree ensembles; neural sequence models; physics-informed and hybrid models. Benchmark against naive baselines and use time-ordered validation to avoid leakage.

## 7. Uncertainty and calibration

Separate aleatoric and epistemic uncertainty where the model supports it. Evaluate bias, variance, RMSE/MAE, likelihood, calibration, coverage, sharpness and residual structure. Confidence intervals are not prediction intervals. A point forecast without horizon and uncertainty semantics is incomplete.

## 8. Failure modes

Model mismatch, non-identifiability, aliasing, correlated noise, outliers, nonstationarity, data leakage, drift, overconfidence, poor calibration, filter divergence, numerical ill-conditioning and unmodeled latency. State assumptions and out-of-distribution behavior.

## 9. Engineering applications

Sensor fusion, IMU/GNSS navigation, robotics localization, motor-state estimation, fault detection, predictive maintenance, radar/sonar, power-system monitoring, communication receivers, medical instrumentation and industrial process control.

## 10. Verification

Use synthetic known-truth cases, independent reference measurements, residual/innovation analysis, ablation, Monte Carlo studies and field tests. Preserve train/test temporal boundaries. Report the exact dataset revision, sampling, model parameters and random seeds.
