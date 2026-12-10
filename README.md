# ansys-fluent

A smoke test for driving ANSYS Fluent 2026 R1 from Python with PyFluent.

`smoke_test.py` launches a headless 3D double-precision solver on 2 cores, prints the PyFluent and Fluent versions and the launch time, then exits.

## Requirements

- ANSYS Fluent 2026 R1 with a valid license
- Python with `ansys-fluent-core` installed

## Run

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\pip install ansys-fluent-core
```

```powershell
.venv\Scripts\python smoke_test.py
```
