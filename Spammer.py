import os
import sys
import subprocess

a = "\033[1;30m"
m = "\033[1;31m"
h = "\033[1;32m"
k = "\033[1;33m"
b = "\033[1;34m"
u = "\033[1;35m"
c = "\033[1;36m"
p = "\033[1;37m"
o = "\033[38;5;214m"
r = "\033[0m"

def main():
    os.system("clear")

    v = sys.version_info
    ver = f"{v.major}.{v.minor}"

    print(f"{p}[{h}*{p}] Versi Python{h} {ver}")
    print(f"{p}[{h}*{p}] Script Client Sedang Dijalankan, Tunggu Sebentar{m}...\n")

    print("\033[?25l", end="", flush=True)

    if v.major == 3 and v.minor == 13:
        script = "client3-13.py"
    elif v.major == 3 and v.minor == 14:
        script = "client3-14.py"
    else:
        print(f"\n{p}[{m}!{p}] Versi Python {h}{ver} {p}tidak didukung. Gunakan {h}3.13{p} atau{h} 3.14.{r}")
        print("\033[?25h", end="", flush=True)
        sys.exit(1)

    here = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(here, script)

    if not os.path.exists(target):
        print(f"\n{p}[{m}!{p}] File{h} {script} {p}tidak ditemukan di {h}{here}.")
        print("\033[?25h", end="", flush=True)
        sys.exit(1)

    try:
        subprocess.run([sys.executable, target], check=False)
    finally:
        print("\033[?25h", end="", flush=True)

if __name__ == "__main__":
    main()
