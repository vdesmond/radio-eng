# Radio Engineering Labs

Lab assignments from EURECOM's Radio Engineering course, covering propagation modelling, cellular network planning, channel sounding, ray tracing, and 5G NR measurements.

## Structure

Each lab follows a similar layout (though not all directories may be present):

```
labN/
├── labN.pdf (or .docx)            
├── report/             
│   ├── main.tex
│   ├── main.pdf
│   └── imgs/          
├── src/                
├── data/               
└── imgs/               
```

## Labs

### [Lab 1 — RSSI & Two-Path Model](lab1/)
Path-loss modelling from real Wi-Fi RSSI measurements and analytical two-ray ground reflection.

- Scripts for RSSI vs distance fitting and max-range estimation
- Datasets: omni antenna RSSI measurements (boat test campaign)

### [Lab 2 — Cellular Network Planning](lab2/)
OAI eNodeB parameter tuning and densification scenarios using coverage simulators.

- Antenna parameter optimisation (height, tilt)
- Densification scenarios comparing 1 vs 2 eNBs
- MCS analysis across PDSCH/PUSCH

### [Lab 3 — Channel Sounding](lab3/)
Narrowband and wideband fading characterisation from EURECOM SRS measurements.

- Large-scale / small-scale fading statistics (Nakagami, Rice)
- Wideband PDP analysis for LOS and NLOS

### [Lab 4 — Ray Tracing](lab4/)
Deterministic propagation modelling with SIONNA on an EURECOM campus 3D model.

- Jupyter notebook for SIONNA ray-tracing experiments
- Simulation configs and PLY meshes for the campus geometry
- CFR/CIR analysis, delay spread, radiomap cross-sections
- Parameter sweeps over antenna configurations

### [Lab 5 — 5G NR OAI Measurements](lab5/)
Hands-on 5G NR measurements on the OAIBOX

- Screenshots from O&M interface across multiple OAIBOX lab exercises
- QPSK vs 64QAM, DDDSU vs DDSUU TDD patterns, LoS vs NLoS

---

Authored by **Vignesh Mohan** (vignesh.mohan@eurecom.fr)