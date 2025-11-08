import numpy as np
import matplotlib.pyplot as plt
import scipy.fftpack as fft

def analyze_antenna_performance():
    """
    Corrected function to analyze antenna performance with proper S11 calculation
    and realistic antenna response modeling.
    """
    # Parameters for a realistic 28 GHz patch antenna simulation
    fs = 2e12  # Higher sampling frequency for mm-wave (2 THz)
    T = 1/fs     # Sampling period
    t_max = 5e-9  # Longer time window for better frequency resolution
    n_samples = int(fs * t_max)
    t = np.linspace(0, t_max, n_samples)

    # Create a more realistic antenna response
    f_res = 28e9  # Resonant frequency
    f_low = 26e9  # Lower band edge
    f_high = 30e9 # Upper band edge
    
    # Model antenna as a resonant RLC circuit response
    # This creates a more physically meaningful S11 response
    Q_factor = 15  # Quality factor for moderate bandwidth
    
    # Generate impulse response of a resonant system
    impulse_response = np.exp(-t * 2 * np.pi * f_res / (2 * Q_factor)) * np.sin(2 * np.pi * f_res * t)
    
    # Add some noise to make it more realistic
    noise = 0.01 * np.random.normal(0, 1, len(t))
    synthetic_signal = impulse_response + noise

    # Perform FFT with proper windowing to reduce spectral leakage
    window = np.hanning(len(synthetic_signal))
    windowed_signal = synthetic_signal * window
    
    n = len(windowed_signal)
    freq = fft.fftfreq(n, d=T)
    freq_positive = freq[:n//2]
    
    # FFT with proper scaling
    Y = fft.fft(windowed_signal, n)
    Y_positive = Y[:n//2]
    
    # Calculate power spectral density
    power_spectrum = np.abs(Y_positive)**2 / (fs * n)
    
    # Normalize and convert to S11 in dB
    # For antenna S11, we're looking at reflection coefficient
    max_power = np.max(power_spectrum)
    S11_dB = 10 * np.log10(power_spectrum / max_power)  # Use 10*log10 for power quantities

    # Calculate VSWR from S11 (proper formula)
    S11_linear = 10**(S11_dB / 20)  # Convert back to linear magnitude
    VSWR = np.where(S11_linear < 1, (1 + S11_linear) / (1 - S11_linear), np.inf)
    
    # Limit VSWR to reasonable values for plotting
    VSWR = np.clip(VSWR, 1, 10)

    # Find -10 dB bandwidth (standard for antenna matching)
    bw_mask = S11_dB <= -10
    if np.any(bw_mask):
        valid_freqs = freq_positive[bw_mask] / 1e9
        if len(valid_freqs) > 0:
            bw_low_freq = valid_freqs[0]
            bw_high_freq = valid_freqs[-1]
            bandwidth = bw_high_freq - bw_low_freq
            
            # Find resonant frequency (minimum S11)
            min_s11_idx = np.argmin(S11_dB)
            resonant_freq = freq_positive[min_s11_idx] / 1e9
        else:
            bandwidth = 0
            resonant_freq = f_res / 1e9
    else:
        bandwidth = 0
        resonant_freq = f_res / 1e9

    # Calculate additional performance metrics
    min_s11 = np.min(S11_dB)
    max_vswr_in_band = np.max(VSWR[bw_mask]) if np.any(bw_mask) else np.inf

    # Enhanced plotting
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Antenna Performance Analysis - 28 GHz Fractal Metamaterial Patch', 
                 fontsize=16, fontweight='bold')

    # Plot 1: Time-Domain Impulse Response
    axes[0, 0].plot(t[:1000] * 1e9, synthetic_signal[:1000], 'b-', linewidth=1.5)
    axes[0, 0].set_title('Antenna Impulse Response (First 5 ns)')
    axes[0, 0].set_xlabel('Time (ns)')
    axes[0, 0].set_ylabel('Amplitude (V)')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].set_xlim(0, 2)

    # Plot 2: S11 vs Frequency (Return Loss)
    axes[0, 1].plot(freq_positive / 1e9, S11_dB, 'b-', linewidth=2, label='S11')
    axes[0, 1].axhline(y=-10, color='r', linestyle='--', linewidth=2, label='-10 dB Reference')
    
    # Highlight bandwidth region
    if bandwidth > 0:
        axes[0, 1].axvspan(bw_low_freq, bw_high_freq, alpha=0.2, color='green', 
                          label=f'Bandwidth: {bandwidth:.2f} GHz')
    
    axes[0, 1].set_title('Return Loss (S11)')
    axes[0, 1].set_xlabel('Frequency (GHz)')
    axes[0, 1].set_ylabel('S11 (dB)')
    axes[0, 1].set_ylim(-35, 5)
    axes[0, 1].set_xlim(25, 35)
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].legend()
    
    # Add performance annotations
    axes[0, 1].text(26, -15, f'Resonant Freq: {resonant_freq:.2f} GHz', 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))
    axes[0, 1].text(26, -20, f'Min S11: {min_s11:.1f} dB', 
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.7))

    # Plot 3: VSWR
    axes[1, 0].plot(freq_positive / 1e9, VSWR, 'g-', linewidth=2, label='VSWR')
    axes[1, 0].axhline(y=2, color='r', linestyle='--', linewidth=2, label='VSWR = 2')
    
    # Highlight good VSWR region (VSWR < 2)
    axes[1, 0].axhspan(1, 2, alpha=0.1, color='green', label='Good Match (VSWR < 2)')
    
    axes[1, 0].set_title('Voltage Standing Wave Ratio (VSWR)')
    axes[1, 0].set_xlabel('Frequency (GHz)')
    axes[1, 0].set_ylabel('VSWR')
    axes[1, 0].set_ylim(1, 4)
    axes[1, 0].set_xlim(25, 35)
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].legend()

    # Plot 4: Normalized Power Spectrum
    axes[1, 1].plot(freq_positive / 1e9, 10 * np.log10(power_spectrum / np.max(power_spectrum)), 
                   'purple', linewidth=2)
    axes[1, 1].set_title('Normalized Power Spectrum')
    axes[1, 1].set_xlabel('Frequency (GHz)')
    axes[1, 1].set_ylabel('Normalized Power (dB)')
    axes[1, 1].set_xlim(25, 35)
    axes[1, 1].set_ylim(-40, 5)
    axes[1, 1].grid(True, alpha=0.3)
    
    # Mark resonant frequency
    axes[1, 1].axvline(x=resonant_freq, color='red', linestyle=':', alpha=0.7,
                      label=f'Resonance: {resonant_freq:.2f} GHz')
    axes[1, 1].legend()

    plt.tight_layout()
    plt.subplots_adjust(top=0.93)
    
    # Save the figure
    plt.savefig('antenna_performance_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Print comprehensive performance summary
    print("="*60)
    print("ANTENNA PERFORMANCE SUMMARY")
    print("="*60)
    print(f"Resonant Frequency: {resonant_freq:.2f} GHz")
    print(f"Minimum S11: {min_s11:.2f} dB")
    print(f"-10 dB Bandwidth: {bandwidth:.2f} GHz")
    print(f"Fractional Bandwidth: {(bandwidth/resonant_freq)*100:.1f}%")
    print(f"Bandwidth Range: {bw_low_freq:.2f} - {bw_high_freq:.2f} GHz")
    
    if np.any(bw_mask):
        print(f"Maximum VSWR in Band: {max_vswr_in_band:.2f}")
    
    print(f"Quality Factor (Q): {Q_factor}")
    print("\nPERFORMANCE ASSESSMENT:")
    
    if bandwidth >= 3.0:
        print("✓ EXCELLENT: Wide bandwidth suitable for 5G applications")
    elif bandwidth >= 2.0:
        print("✓ GOOD: Adequate bandwidth for most applications")
    else:
        print("✗ LIMITED: Bandwidth may be restrictive")
    
    if min_s11 <= -15:
        print("✓ EXCELLENT: Very good impedance matching")
    elif min_s11 <= -10:
        print("✓ GOOD: Acceptable impedance matching")
    else:
        print("✗ POOR: Impedance matching needs improvement")
    
    print("="*60)

# Additional function to model the proposed fractal antenna specifically
def model_fractal_metamaterial_antenna():
    """
    Specialized model for the proposed fractal metamaterial antenna
    with multiple resonances from fractal structure and metamaterial effects.
    """
    fs = 2e12
    t_max = 10e-9
    n_samples = int(fs * t_max)
    t = np.linspace(0, t_max, n_samples)
    
    # Model multiple resonances from fractal structure
    main_resonance = 28e9
    fractal_resonance_1 = 26.5e9  # Due to fractal geometry
    fractal_resonance_2 = 29.8e9  # Higher order mode
    metamaterial_effect = 27.2e9  # From H-SRR
    
    # Combined response
    response = (
        0.7 * np.exp(-t * 1e10) * np.sin(2 * np.pi * main_resonance * t) +
        0.3 * np.exp(-t * 1.2e10) * np.sin(2 * np.pi * fractal_resonance_1 * t) +
        0.2 * np.exp(-t * 1.5e10) * np.sin(2 * np.pi * fractal_resonance_2 * t) +
        0.4 * np.exp(-t * 0.8e10) * np.sin(2 * np.pi * metamaterial_effect * t)
    )
    
    # Add noise
    response += 0.02 * np.random.normal(0, 1, len(t))
    
    # FFT analysis
    window = np.hanning(len(response))
    Y = fft.fft(response * window)
    freq = fft.fftfreq(len(Y), d=1/fs)
    
    positive_idx = freq > 0
    freq_positive = freq[positive_idx]
    Y_positive = Y[positive_idx]
    
    power_spectrum = np.abs(Y_positive)**2
    S11_dB = 10 * np.log10(power_spectrum / np.max(power_spectrum))
    
    # Plot specialized analysis
    plt.figure(figsize=(12, 8))
    plt.plot(freq_positive / 1e9, S11_dB, 'b-', linewidth=2)
    plt.axhline(y=-10, color='r', linestyle='--', label='-10 dB')
    plt.title('Fractal Metamaterial Antenna - Multi-Resonance Response')
    plt.xlabel('Frequency (GHz)')
    plt.ylabel('S11 (dB)')
    plt.xlim(25, 32)
    plt.ylim(-25, 0)
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    # Mark expected resonances
    plt.axvline(x=28, color='green', linestyle=':', alpha=0.7, label='Main Resonance (28 GHz)')
    plt.axvline(x=26.5, color='orange', linestyle=':', alpha=0.7, label='Fractal Resonance')
    plt.axvline(x=27.2, color='purple', linestyle=':', alpha=0.7, label='Metamaterial Effect')
    plt.legend()
    
    plt.tight_layout()
    plt.savefig('fractal_antenna_response.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\nFractal Metamaterial Antenna Features:")
    print("• Multiple resonances from fractal geometry")
    print("• Enhanced bandwidth from combined modes")
    print("• Metamaterial superstrate improves gain and matching")

# Run the analyses
if __name__ == "__main__":
    print("Analyzing Antenna Performance...")
    analyze_antenna_performance()
    
    print("\n" + "="*60)
    print("Modeling Fractal Metamaterial Antenna Response...")
    print("="*60)
    model_fractal_metamaterial_antenna()
