import math

MU_0 = 4 * math.pi * 1e-7
RHO_COPPER = 1.68e-8  # Ohm*m (20 C)


def skin_depth(freq_hz: float) -> float:
    return math.sqrt(RHO_COPPER / (math.pi * freq_hz * MU_0))


def wheeler_spiral_inductance(outer_radius_m: float, inner_radius_m: float, turns: int) -> float:
    """Duzlemsel spiral bobin icin Wheeler yaklasimi (Henry)."""
    avg_radius = 0.5 * (outer_radius_m + inner_radius_m)
    width = outer_radius_m - inner_radius_m
    num = (turns ** 2) * (avg_radius ** 2)
    den = (8 * avg_radius) + (11 * width)
    return (num / den) * 1e-6 * 39.37


def resonant_capacitance(inductance_h: float, freq_hz: float) -> float:
    return 1.0 / (((2 * math.pi * freq_hz) ** 2) * inductance_h)


if __name__ == "__main__":
    f_res = 145_000.0
    r_out = 0.11
    r_in = 0.065
    n_turns = 8

    delta_mm = skin_depth(f_res) * 1000.0
    l_uh = wheeler_spiral_inductance(r_out, r_in, n_turns) * 1e6
    c_nf = resonant_capacitance(l_uh * 1e-6, f_res) * 1e9

    print(f"Calisma Frekansi      : {f_res / 1000:.1f} kHz")
    print(f"Bakir Deri Derinligi  : {delta_mm:.3f} mm")
    print(f"Bobin Enduktansi (L)  : {l_uh:.2f} uH")
    print(f"Rezonans Kondansatoru : {c_nf:.2f} nF")
