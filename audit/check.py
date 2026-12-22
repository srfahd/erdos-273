"""Ejecuta todas las comprobaciones independientes de audit/.

Desde la raíz del repositorio:

    python3 -B -m audit.check          # completo, unos siete minutos
    python3 -B -m audit.check --quick  # reducido, unos dos minutos
"""

import argparse
import subprocess
import sys
import time

FULL = [
    ("compare", ["--cases", "20000"]),
    ("measure", ["--cases", "1260"]),
    ("exhaust", []),
    ("compress", ["--cases", "600"]),
    ("small", ["--cases", "2000"]),
    ("rows", ["--cases", "2100"]),
    ("powers", ["--cases", "1200"]),
    ("fibres", ["--cases", "300"]),
    ("private", []),
    ("numbers", []),
    ("stage", ["--stages", "6"]),
    ("crossing", ["--stages", "2"]),
    ("normal", []),
]
QUICK = [
    ("compare", ["--cases", "4000"]),
    ("measure", ["--cases", "210"]),
    ("exhaust", []),
    ("compress", ["--cases", "90"]),
    ("small", ["--cases", "300"]),
    ("rows", ["--cases", "420"]),
    ("powers", ["--cases", "240"]),
    ("fibres", ["--cases", "60"]),
    ("private", ["--cases", "200"]),
    ("numbers", []),
    ("stage", ["--stages", "2"]),
    ("crossing", ["--stages", "1"]),
    ("normal", ["--quick"]),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    for name, options in QUICK if args.quick else FULL:
        start = time.time()
        print(f"== audit.{name} {' '.join(options)}", flush=True)
        done = subprocess.run([sys.executable, "-B", "-m", f"audit.{name}", *options])
        if done.returncode:
            sys.exit(f"audit.{name} ha fallado")
        print(f"   {time.time() - start:.0f} s", flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
