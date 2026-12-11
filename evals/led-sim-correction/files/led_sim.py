"""Simple LED -> tissue -> photodiode signal model for the PPG prototype."""
import numpy as np

# --- Baseline parameters (locked for the v2 comparison) ---
LED_DRIVE_MA = 8.0            # LED drive current, mA
LED_EFFICIENCY_MW_PER_MA = 0.9
TISSUE_ATTENUATION = 0.012    # fraction of emitted light reaching the PD
PD_RESPONSIVITY_A_PER_W = 0.45
DARK_CURRENT_NA = 2.5         # photodiode dark current, nA
NOISE_RMS_NA = 0.8            # front-end noise, nA rms
SAMPLE_RATE_HZ = 100
DURATION_S = 10


def simulate(seed=0):
    rng = np.random.default_rng(seed)
    t = np.arange(0, DURATION_S, 1 / SAMPLE_RATE_HZ)
    pulsatile = 1 + 0.02 * np.sin(2 * np.pi * 1.2 * t)   # ~72 bpm, 2% AC
    optical_mw = LED_DRIVE_MA * LED_EFFICIENCY_MW_PER_MA * TISSUE_ATTENUATION * pulsatile
    pd_current_na = optical_mw * 1e-3 * PD_RESPONSIVITY_A_PER_W * 1e9
    pd_current_na = pd_current_na + DARK_CURRENT_NA
    measured = pd_current_na + rng.normal(0, NOISE_RMS_NA, t.size)
    return t, measured


def snr_db(signal):
    ac = signal - signal.mean()
    dc = signal.mean()
    return 20 * np.log10(dc / ac.std())


if __name__ == "__main__":
    t, sig = simulate()
    print(f"SNR: {snr_db(sig):.2f} dB")
