# Signals, Waves and Spectral Analysis

## 1. Signal taxonomy

A signal is a function or sequence carrying information about a phenomenon or system.

- Continuous-time / discrete-time.
- Analog / digital.
- Deterministic / stochastic.
- Periodic / aperiodic.
- Energy / power signal.
- Scalar / vector / multichannel.
- Stationary / non-stationary.
- Causal / non-causal (in mathematical/system definitions).
- Baseband / passband.
- Real / complex-valued.
- Impulse, step, ramp, pulse, sinusoid, chirp, noise and modulated signals.

## 2. Sampling and reconstruction

Sampling frequency fs, sampling period Ts=1/fs, quantization, anti-alias filtering, reconstruction and sample-and-hold. Nyquist conditions depend on band-limiting assumptions; practical anti-alias filters require transition bands. Distinguish aliasing from quantization error and timing jitter.

## 3. Time and frequency representations

- Time-domain waveform and transient response.
- Fourier series for periodic signals.
- Continuous-time Fourier transform (CTFT).
- Discrete-time Fourier transform (DTFT).
- Discrete Fourier transform (DFT) and FFT algorithms.
- Laplace transform for continuous-time system analysis.
- Z-transform for discrete-time systems.
- Short-time Fourier transform (STFT) and spectrogram.
- Wavelet transform for multiresolution/time-frequency analysis.
- Power spectral density (PSD), cross-spectrum and coherence.
- Hilbert transform and analytic signal for envelope/instantaneous phase contexts.

## 4. Wave physical classes

- Mechanical: acoustic, elastic, seismic, surface and fluid waves.
- Electromagnetic: radio, microwave, infrared, visible, ultraviolet, X-ray and gamma domains.
- Optical: guided, radiative, evanescent and fiber modes.
- Matter waves: quantum-mechanical wavefunctions (not classical material oscillation).
- Diffusion/transport equations may exhibit wave-like or non-wave behavior depending on governing equations; do not label every propagating disturbance a wave.

## 5. Wave properties

Amplitude, phase, frequency, angular frequency, wavelength, wavenumber, propagation speed, group velocity, phase velocity, polarization, dispersion, attenuation, impedance, reflection, transmission, refraction, diffraction, interference, superposition and mode structure.

For a sinusoid, omega=2*pi*f, k=2*pi/lambda, and phase velocity vp=omega/k=f*lambda when the definitions apply. In dispersive media, phase and group velocities differ; energy/information transport must be interpreted with the medium and pulse model.

## 6. System response and measurement

Impulse response, step response, transfer function, frequency response, bandwidth, gain, phase delay, group delay, noise floor, dynamic range, SNR, THD, SFDR, coherence and calibration. Measurement chains must account for sensor bandwidth, loading, grounding, impedance matching, sampling and uncertainty.

## 7. Spectral estimation

Periodogram, averaged/Welch PSD, multitaper, parametric AR/MA/ARMA estimates and time-frequency methods. Window choice trades spectral leakage, resolution and variance. Record sample rate, segment length, window, overlap, detrending, units, normalization and confidence/uncertainty assumptions.

## 8. Engineering applications

Audio/acoustics, vibration and condition monitoring, power quality, RF and communications, radar/sonar, biomedical signals, motor drives, sensor arrays, structural health monitoring, geophysics and optical communications.

## 9. Analysis workflow

Acquire → calibrate → validate sampling → inspect time series → remove/label artifacts → choose transform/estimator → quantify uncertainty → interpret physical mechanism → cross-check against independent evidence. Do not infer causation from spectral correlation alone.
