# Symmetry in three dimensions
Start with the four-page PDF and methods.md. The tables and source reproduce the measurements. Run in a scratch copy since the scripts overwrite result tables. Python 3.10+ needs NumPy, SciPy and pandas. C++17 is used for the two larger nonlinear runs. Report generation also requires ReportLab and the DejaVu TTF files in the location indicated in report.py. Calculations do not require the PDF libraries.

Run from this folder on Linux.

    export OPENBLAS_NUM_THREADS=1
    (cd baseline && python study.py && python check.py)
    python waves.py
    python controls.py
    python walls.py
    g++ -O3 -std=c++17 slab.cpp -o run4
    g++ -O3 -std=c++17 slab6.cpp -o run6
    ./run4 > slab4.csv
    ./run6 > slab6.csv
    python analyze.py slab4
    python analyze.py slab6
    python verify.py
    python report.py

The 6×6 run can take several minutes on a single CPU. The smaller simulation also truncates magnitudes below 1e−90 to zero to avoid slow subnormal arithmetic. The two runs differ in random perturbations as well as transverse size. Their comparison is a sensitivity check. The filename old.csv preserves the earlier 1D table for regression testing.

### Reading the outputs
- waves.csv contains all weak-wave sweeps. wave_summary.csv focuses on q=4 and speed fraction 0.6. worst.csv and checks.txt aggregate the highest residuals across the full set. direct3d.csv checks real-space propagation against Fourier evolution. moments.csv lists link moments. fields.csv compares two mixed fields.
- walls.csv gives individual projected solutions. d=1,2,3 are the axis, face diagonal and body diagonal. Both mesh spacings appear for selected scales. wall_summary.csv gives absolute power fits for the finer mesh. The labels axis, face, cube, space4, both4 and biased are defined in methods.md.
- slab4.csv and slab6.csv record the full time traces sampled every eight updates. The corresponding summary files include the fitted coasting speed, predicted ratio, clock data, fit residuals and maximum transverse spread. Nonlinear direct runs use the 6-neighbor sine rule only.
- All errors are dimensionless fractions unless marked otherwise. A clock ratio of 0.79 means 79% of the corresponding resting rate. Fitted exponents are deterministic summaries, not statistical confidence estimates. A passing tolerance applies only to the specified observables on sampled inputs.
