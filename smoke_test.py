"""Smoke test: launch Fluent 2026 R1 headless via PyFluent, report version, exit."""

import time

import ansys.fluent.core as pyfluent

t0 = time.time()
solver = pyfluent.launch_fluent(
    mode="solver",
    precision="double",
    dimension=3,
    processor_count=2,
    ui_mode="no_gui",
    product_version=pyfluent.FluentVersion.v261,
)
print(f"PyFluent {pyfluent.__version__} connected to Fluent {solver.get_fluent_version()}")
print(f"Launch took {time.time() - t0:.1f} s")
solver.exit()
print("Fluent exited cleanly.")
