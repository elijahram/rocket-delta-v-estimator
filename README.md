# Rocket Delta-V Estimator 🛰️

A Python CLI tool that estimates the delta-v and burn time of real rockets using the Tsiolkovsky Rocket Equation. Includes presets for iconic rockets like the Falcon 9 and Saturn V, with support for custom inputs.

## The Math
Tsiolkovsky Rocket Equation is a mathematical equation that describes the motion of vehicles that follow the basic principles of a rocket - a device that can apply acceleration to itself using thrust by expelling part of its mass with high velocity and can thereby move due to the conservation of momentum:
    
    Δv = ve × ln(m0 / mf)

    - Δv  = delta-v, change in velocity (m/s)
    - ve  = effective exhaust velocity (m/s)
    - m0  = initial mass, fully fueled (kg)
    - mf  = final mass, after burn (kg)


## How to Run
```bash
git clone https://github.com/YOUR-USERNAME/rocket-delta-v-estimator
cd rocket-delta-v-estimator
python estimator.py
```

## What I Learned
Implemented Tsiolkovsky Rocket Equation in Python to be able to calculate the estimated delta-v and burn time for the Falcon 9, Falcon Heavy, and Aturn V. There is also an option to calculate your own rocket's delta-v and burn time, if exhaust velocity, initial mass, and final mass is input. Part of a larger series of aerospace software projects to refamiliarize myself with aerospace concepts.