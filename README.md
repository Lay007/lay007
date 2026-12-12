# Alexander Lyubko | Lay007

**DSP / C++ / FPGA / SDR Engineer**  
C++17 DSP • Communication systems • Fixed-point DSP • Zynq/AD936x • Verilog • MATLAB/Simulink  
Candidate of Technical Sciences — a research degree broadly comparable to a PhD

[LinkedIn](https://linkedin.com/in/alexander-lyubko-dsp) · [Engineering portfolio](https://lay007.github.io) · [Case studies](https://lay007.github.io/case-studies.html) · [laymob@gmail.com](mailto:laymob@gmail.com)

I help R&D teams turn DSP and communication algorithms into verified C++ implementations and FPGA/RTL systems. My work is evidence-driven: reference models, deterministic test vectors, fixed-point design, FPGA/SDR integration, measurements, and reproducible engineering reports.

## Selected engineering results

- **Zynq/AD936x QPSK:** 5.6 million fabric-loopback bits with zero errors; reported BER upper bound below `5.34e-7`.
- **Two-board RF link:** differential QPSK over a 915 MHz cabled link with whole-burst rotation failures eliminated and payload BER around `4e-4`.
- **LoRa/SX1262 → ZynqSDR (M9):** 732/732 captured packets passed payload CRC across the 500-attempt and overnight hardware campaigns, with zero detection misses.
- **LoRa FPGA PER (M11, SF7/BW125, CR 4/5):** measured PER 10% threshold ≈ −7.8 dB SNR versus ≈ −8.2 dB for the known-timing model ([method and results](https://github.com/Lay007/zynq-lora-phy/blob/main/docs/per-curves-experiment.md)). The comparison is not an absolute receiver sensitivity rating.
- **FPGA timing:** a continuous PL sample-time counter was verified across 47 captures spanning 803.7 s.
- **Traceable implementation flow:** MATLAB/Simulink reference models → fixed-point design → generated/manual RTL → Zynq/AD936x → RF/IQ measurements.

## What I do

- **C++ DSP development** — implementation and review of FIR, Goertzel, resampling and correlation algorithms; deterministic tests, CMake integration and benchmarks.
- **DSP / FPGA R&D** — reference models, fixed-point implementation, RTL verification, Zynq/AD936x integration and measurable acceptance criteria.
- **MATLAB / Simulink → hardware** — reference models, numerical design, test vectors, HDL-oriented architecture, generated RTL, and Zynq integration.
- **Technical review and debugging** — focused work on DSP, SDR, synchronization, RF/IQ measurement, FPGA implementation, and reproducibility problems.

For focused R&D, consulting, or technical review work, contact me via [email](mailto:laymob@gmail.com) or [LinkedIn](https://linkedin.com/in/alexander-lyubko-dsp).

## Upstream open-source contributions

- **[Verilator PR #9019](https://github.com/verilator/verilator/pull/9019)** (merged November 5, 2026) — fixed false `UNUSEDSIGNAL` warnings for SystemVerilog class members, preserving per-bit diagnostics for partial and nested packed selections. Accepted after maintainer review, regression CI, and RTLMeter validation.

## Flagship projects

### [cpp-dsp-showcase](https://github.com/Lay007/cpp-dsp-showcase)

A reusable C++17 DSP library with FIR, Goertzel, GCC-PHAT and rational resampling, deterministic tests, optional AVX2 acceleration, CMake package export and documented benchmark methods. Start with the [reviewer quick check](https://github.com/Lay007/cpp-dsp-showcase/blob/main/docs/reviewer-quick-check.md).

### [zynq-sdr-course](https://github.com/Lay007/zynq-sdr-course)

An end-to-end SDR engineering course and evidence base built around Zynq-7020 + AD936x. It connects signal theory, DSP models, fixed-point design, Verilog/FPGA, RF integration, IQ capture, and measurement reporting.

The in-fabric QPSK modem is validated on two independent boards over a controlled RF path, with reproducible RTL tests, machine-readable results, timing/resource reports, and measurement documentation.

### [zynq-lora-phy](https://github.com/Lay007/zynq-lora-phy)

A LoRa PHY and ToA/TDoA positioning research platform with a traceable MATLAB → Simulink → generated Verilog → ZynqSDR path.

The implementation includes continuous-IQ acquisition, LoRa decoding, BER/PER evaluation, fractional ToA, fixed-point streaming processing, generated HDL, hardware packet reception and PL timestamp metadata. M9 hardware campaigns reached 732/732 CRC-valid captured packets with zero detection misses. M11 reports measured FPGA SF7/BW125 PER curves for CR 4/5–4/8; the CR 4/5 PER 10% threshold is ≈ −7.8 dB SNR, compared with ≈ −8.2 dB in the known-timing model.

The next research milestones are controlled delay calibration, inter-receiver synchronization and synchronized multi-receiver TDoA; the repository does not yet claim calibrated hardware positioning.

### [embedded-dsp](https://github.com/Lay007/embedded-dsp)

On the STM32F767, I checked a 31-tap CMSIS-DSP FIR against an independent convolution of recorded ADC samples. All 12,288 outputs passed in the baseline run at 48 kHz. The [measurement report](https://github.com/Lay007/embedded-dsp/blob/main/experiments/003_dac_adc/results/README.md) also documents why a later run with an oscilloscope connected was rejected.

## Start here

| Repository | What it demonstrates |
|---|---|
| [cpp-dsp-showcase](https://github.com/Lay007/cpp-dsp-showcase) | C++ DSP kernels, deterministic tests, benchmarks, CMake packaging |
| [zynq-sdr-course](https://github.com/Lay007/zynq-sdr-course) | DSP model → fixed-point RTL → Zynq/AD936x → RF measurement |
| [zynq-lora-phy](https://github.com/Lay007/zynq-lora-phy) | LoRa PHY, real IQ, generated HDL, measured PER, ToA/TDoA research |
| [network-quality-assessment](https://github.com/Lay007/network-quality-assessment) | Latency/jitter methodology, timestamp credibility, and reproducible reports |
| [script-toolbox](https://github.com/Lay007/script-toolbox) | Repeatable Windows, SSH, Git, and workstation automation |

## Engineering approach

| Principle | Evidence |
|---|---|
| Model before implementation | MATLAB/Simulink and software reference models |
| Share deterministic evidence | Common test vectors across software, RTL, and hardware |
| Measure the real system | BER/PER/EVM/SNR, IQ captures, timestamps, timing/resource reports |
| Preserve provenance | Versioned configurations, manifests, raw counts, and known limitations |
| Make results reviewable | CI, bilingual documentation, experiment guides, and concise case studies |

![Engineering pipeline](assets/engineering_pipeline.svg)
