#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
black_hole_energy.py
===================

Reproducible calculations for the paper
"El Motor Oscuro: un marco cuantitativo para extraer energía de agujeros
negros".

The script is deliberately dependency-free (Python standard library only) so
that every number quoted in the paper can be regenerated on any machine.

Usage
-----
    python3 scripts/black_hole_energy.py
    python3 scripts/black_hole_energy.py --latex   # LaTeX-ready table rows

Author: OpenCode Research
License: CC BY 4.0
"""

from __future__ import annotations

import argparse
import math

# ---------------------------------------------------------------------------
# Physical constants (SI unless stated otherwise)
# ---------------------------------------------------------------------------
C = 2.99792458e8          # speed of light [m/s]
G = 6.67430e-11          # gravitational constant [m^3 kg^-1 s^-2]
M_SUN = 1.98847e30       # solar mass [kg]
M_EARTH = 5.9722e24      # Earth mass [kg]
YEAR = 3.15576e7         # Julian year [s]
DAY = 86400.0            # day [s]
MU0 = 4.0e-7 * math.pi   # vacuum magnetic permeability [H/m]
EPS0 = 8.8541878128e-12   # vacuum permittivity [F/m]
R_SUN_LUM = 3.828e26     # solar luminosity [W]
EARTH_ENERGY_YEAR = 6.2e20  # world primary energy consumption [J/yr]

GLOBAL_ENERGY_MW = EARTH_ENERGY_YEAR / YEAR


def geometric_time(mass_kg: float) -> float:
    """Time scale t_M = G M / c^2 in seconds."""
    return G * mass_kg / C**2


def r_plus(a_star: float, mass_kg: float) -> float:
    """Outer horizon radius r_+ = M(1+sqrt(1-a^2)) in units of G M / c^2."""
    a = a_star
    return mass_kg * G / C**2 * (1.0 + math.sqrt(max(0.0, 1.0 - a * a)))


def geome_time(mass_kg: float) -> float:
    """Geometric time t_M = G M / c^2 in seconds (used by growth_time)."""
    return G * mass_kg / C**2


def m_irr(mass_kg: float, a_star: float) -> float:
    """Irreducible mass M_irr = M*sqrt((1+sqrt(1-a^2))/2)."""
    a = a_star
    return mass_kg * math.sqrt((1.0 + math.sqrt(max(0.0, 1.0 - a * a))) / 2.0)


def extractable_fraction(a_star: float) -> float:
    """Fraction of total mass-energy extractable (rotational energy)."""
    return 1.0 - m_irr(1.0, a_star) / 1.0


def rot_energy(mass_kg: float, a_star: float) -> float:
    """Extractable rotational energy E_rot = (M - M_irr) c^2."""
    return (mass_kg - m_irr(mass_kg, a_star)) * C**2


def max_efficiency(a_star: float) -> float:
    """Efficiency of a Penrose-type process at fixed spin.
    eps = (1-a*(1+sqrt(1-a^2)/2)^{-1}... ) — closed form for Kerr:
    eps = 1 - M_irr(a)/(M) * (M/M)  normalized to the initial mass, i.e.
    eps(a) = 1 - sqrt((1+sqrt(1-a^2))/2).
    For the extreme value a=1: eps = 1 - 1/sqrt(2)."""
    a = a_star
    return 1.0 - math.sqrt((1.0 + math.sqrt(max(0.0, 1.0 - a * a))) / 2.0)


def ergo_radius(a_star: float, mass_kg: float) -> float:
    """Static-limit (equator) radius in metres."""
    a = a_star
    r_plus_unit = 1.0 + math.sqrt(max(0.0, 1.0 - a * a))
    return G * mass_kg / C**2 * (2.0 * r_plus_unit)


def bsw_gamma(eps: float) -> float:
    """BSW plateau: E_cm/(2 m) for near-extremal spin, eps = 1 - a*/M."""
    return 4.06 / eps**0.25


def cm_energy_per_energy(eps: float, ratio: float) -> float:
    """E_cm/E for a particle of specific energy E/m falling from infinity.
    E_cm/(2m) ~ 2.41/eps^1/4 * (E/m)^{3/4} (near-extremal plateau)."""
    return 2.0 * 2.41 / eps**0.25 * ratio**0.75


def bsw_critical_angular_momentum(eps: float, e: float = 1.0) -> float:
    """Fine-tuned angular momentum: l = l_crit - O(1) with
    l_crit = a*E*2/sqrt(1-a^2); express as l/(M) in geometric units."""
    a = 1.0 - eps
    return a * e * 2.0 / math.sqrt(max(1e-30, 1.0 - a * a))


def critical_mirror_radius(r0m_over_m: float, m: int, a_star: float) -> float:
    """r0_crit ~ j/(m*Omega_H). Omega_H = a/(2M(1+sqrt(1-a^2))) in
    geometric units; returns r0_crit in units of M."""
    a = a_star
    r_plus_unit = 1.0 + math.sqrt(max(0.0, 1.0 - a * a))
    omega_h = a / (2.0 * r_plus_unit)
    return r0m_over_m / (m * omega_h)


def growth_time(eps: float, m_kg: float, a_star: float) -> float:
    """e-folding time of the fastest superradiant mode with mirror
    r0 = r_crit: tau ~ (M/GM/c^2) * eps^{-2(m-1)} ~ eps^{-1} for m=2.
    Uses t_M * eps^{-1} with an order-unity prefactor (Hod & Hod 2009)."""
    return geome_time(m_kg) / eps


def amplification(t_total: float, tau: float) -> float:
    """Amplitude amplification factor after time t_total."""
    return math.exp(t_total / tau)


def b_z_power(eps: float, b_t: float, mass_kg: float) -> float:
    """Blandford-Znajek power P ~ (kappa/4pi)(Phi^2 Omega_H^2), written as
    P ~ (1/32) mu0^{-1} c B^2 R_+^2 (M/c^2)^0 ... simplified scaling:
    P ~ 4*pi*(c/mu0)*B^2*R_+^2 * eps^2 with R_+ ~ GM/c^2."""
    rp = G * mass_kg / C**2
    return 4.0 * math.pi * (C / MU0) * b_t**2 * rp**2 * eps**2


def b_z_total_energy(b_z_power_w: float, mass_kg: float, eps: float,
                     b_t: float) -> float:
    """Total energy extractable by BZ: the polar-cap field energy
    E ~ (B^2/2mu0) * (4 pi R_+^2) * R_+, capped by the available spin
    energy E_rot (the bomb can never extract more than that)."""
    rp = G * mass_kg / C**2
    e_cap = rot_energy(mass_kg, 1.0 - eps) if eps < 1.0 else rot_energy(mass_kg, 1.0)
    e_field = 0.5 * b_t**2 / MU0 * (4.0 * math.pi * rp**2) * rp
    return min(e_field, e_cap), e_field


def eddington(mass_kg: float) -> float:
    """Eddington luminosity in watts (electron scattering, hydrogen)."""
    sigma_t = 6.65e-29   # Thomson cross section [m^2]
    m_p = 1.6726e-27     # proton mass [kg]
    return 4.0 * math.pi * m_p * C * G * mass_kg / sigma_t


def eddington_lum(mass_kg: float) -> float:
    """Eddington luminosity: L = 1.26e31 (M/M_sun) W."""
    return 1.26e31 * (mass_kg / M_SUN)


def penrose_yield(v_rel: float, m1: float = 1.0, m2: float = 1.0) -> float:
    """Energy yield of a single Penrose fission.
    A particle of rest mass m0 = m1 + m2 at rest at infinity splits into two
    fragments of masses m1, m2 with relative velocity v_rel in the
    centre-of-mass frame. The escape fragment carries at most
    E_2 = m0 c^2 * (1 + (1/2) beta^2 * m1*m2/m0^2 * correction) in flat
    space; relativistically: E_2 = m0 c^2 + (gamma-1) m_red c^2 where
    m_red = m1*m2/m0 is the reduced mass and gamma = 1/sqrt(1-beta^2).
    The yield per unit input mass is (gamma - 1) m_red / m0 + 1.
    Returns the escape energy in units of m0 c^2."""
    beta = v_rel / C
    gamma = 1.0 / math.sqrt(1.0 - min(beta, 0.999999) ** 2)
    m0 = m1 + m2
    m_red = m1 * m2 / m0
    return 1.0 + (gamma - 1.0) * m_red / m0


def superradiant_window(eps: float, m: int) -> tuple[float, float]:
    """Frequency window [0, m*Omega_H) for superradiance, in units of M."""
    a = 1.0 - eps
    r_plus_unit = 1.0 + math.sqrt(max(0.0, 1.0 - a * a))
    omega_h = a / (2.0 * r_plus_unit)
    return (0.0, m * omega_h)


def spin_down_time(mass_kg: float, eps: float, b_t: float) -> float:
    """Time to extract the rotational energy at BZ power (sec)."""
    e_rot = rot_energy(mass_kg, 1.0 - eps)
    p = b_z_power(eps, b_t, mass_kg)
    if p <= 0:
        return float("inf")
    return e_rot / p


def mirror_stress(w: float, r_m: float, mass_kg: float) -> float:
    """Radiation pressure on the mirror for trapped energy W [N/m^2]."""
    area = 4.0 * math.pi * r_m**2
    return w / area


# ---------------------------------------------------------------------------
# Reference black holes
# ---------------------------------------------------------------------------
def bh_examples() -> list[tuple[str, float, float]]:
    """(name, mass in solar masses, a_star)."""
    return [
        ("M37* (BH de 10^6 M_sun)", 1e6, 0.998),
        ("M87* (4.3e9 M_sun)", 4.3e9, 0.9),
        ("Sag A* (4.3e6 M_sun)", 4.3e6, 0.9),
        ("BH stellar (10 M_sun)", 10.0, 0.998),
    ]


def e_1000(m_kg: float) -> float:
    """E_1000 = E/(M c^2) * 1000."""
    return 1000.0 * (m_kg - m_irr(m_kg, 0.998)) / m_kg


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--latex", action="store_true",
                    help="print LaTeX-ready table rows instead of text")
    args = ap.parse_args()

    print("=" * 70)
    print("El Motor Oscuro — cálculos reproducibles")
    print("=" * 70)

    # --- 1. Efficiencies ---------------------------------------------------
    print("\n--- 1. Eficiencia y energía extraíble (rotación) -------------")
    for a in [0.0, 0.5, 0.9, 0.99, 0.998, 0.99999, 1.0]:
        print(f"  a*={a:<8g}  eps={max_efficiency(a):10.4g}   "
              f"E_rot/(M c^2)={extractable_fraction(a):8.4g}")
    print(f"  Cota extrema 1-1/sqrt(2) = {1.0-1.0/math.sqrt(2.0):.6g}")

    # --- 2. Energies -------------------------------------------------------
    print("\n--- 2. Energía extraíble para agujeros de referencia ---------")
    for name, m_sun, a in bh_examples():
        m = m_sun * M_SUN
        e = rot_energy(m, a)
        print(f"  {name:<24s} E_rot={e:.3e} J  "
              f"({extractable_fraction(a)*100:.1f}% de M c^2)  "
              f"= {e/(R_SUN_LUM*YEAR):.3e} veces la luz solar en un año  "
              f"= {e/EARTH_ENERGY_YEAR:.3e} años de consumo global")

    # --- 3. Growth times (calibrated on Cardoso et al. 2004) ---------------
    print("\n--- 3. T tiempos de crecimiento de la bomba -------------------")
    print("    (calibrado en Cardoso, Dias, Lemos, Yoshida 2004: M=1 M_sun,")
    print("     a=0.8, r0=22 M -> tau~0.6 s; r0=200 M -> tau~15 min;")
    print("     M=1e8 M_sun, r0=22 M -> tau~22 a)")
    m_bh = M_SUN
    t_m_sun = geome_time(m_bh)
    cases = [
        ("M=1 M_sun,  a=0.8, r0=22 M", 0.6, "Cardoso et al. 2004"),
        ("M=1 M_sun,  a=0.8, r0=200 M", 900.0, "Cardoso et al. 2004"),
        ("M=1e8 M_sun, a=0.8, r0=22 M", 22.0*YEAR, "Cardoso et al. 2004"),
        ("M=1 M_sun,  extremo, modo max.", 1.477e3/1.7e-3, "Hod & Hod 2010"),
    ]
    for label, tau, src in cases:
        t_1e7 = tau * math.log10(1e7) * math.log(10)
        print(f"  {label:<34s} tau={tau:10.4g} s   "
              f"t(ampl. x10^7)={t_1e7:11.4g} s   [{src}]")
    # For a near-extremal 1 M_sun BH the geometric time is
    print(f"\n  Referencia: t_M(1 M_sun) = G M/c^2 = {t_m_sun:.3e} s")
    print(f"  El modo mas rapido en el limite extremo crece en ~10^3 t_M")

    # --- 4. BZ ------------------------------------------------------------
    print("\n--- 4. Potencia BZ y vida del deposito (M=10^6 M_sun, a*=0.998)")
    mb = 1e6 * M_SUN
    eps_b = 0.002
    e_rot_b = rot_energy(mb, 1.0 - eps_b)
    t_dyn_b = G * mb / C**3
    p_max_b = e_rot_b / t_dyn_b
    print(f"  E_rot = {e_rot_b:.3e} J,  t_dyn = GM/c^3 = {t_dyn_b:.3e} s")
    print(f"  P_max = E_rot/t_dyn = {p_max_b:.3e} W")
    for b in [1e9, 1e10, 1e11, 1e12, 4e12]:
        p = b_z_power(eps_b, b, mb)
        print(f"  B={b:5.1e} T   P_BZ={p:.3e} W  (P_max/P_BZ={p_max_b/p:.2f})")
    # Lifetime of the spin reservoir at the Eddington-capped rate
    l_edd_b = eddington_lum(mb)
    p_life = min(p_max_b, 10*l_edd_b)
    print(f"  Vida del deposito a P=10*L_Edd: {e_rot_b/p_life:.3e} s "
          f"= {e_rot_b/p_life/YEAR:.3e} a")

    # --- 4b. M87* -------------------------------------------------------------
    print("\n--- 4b. M87* (4.3e9 M_sun, a*=0.9) --------------------------")
    m_m87 = 4.3e9 * M_SUN
    e_rot_m87 = rot_energy(m_m87, 0.9)
    t_dyn_m87 = G * m_m87 / C**3
    p_max_m87 = e_rot_m87 / t_dyn_m87
    print(f"  E_rot = {e_rot_m87:.3e} J,  P_max = E_rot/t_dyn = {p_max_m87:.3e} W")
    l_edd_m87 = eddington_lum(m_m87)
    p_life_m87 = min(p_max_m87, 10*l_edd_m87)
    print(f"  Vida del deposito a P=10*L_Edd: {e_rot_m87/p_life_m87:.3e} s "
          f"= {e_rot_m87/p_life_m87/YEAR:.3e} a")
    print(f"  Pmax en unidades de L_Edd: {p_max_m87/l_edd_m87:.3e}x L_Edd")

    # --- 5. Eddington ------------------------------------------------------
    print("\n--- 5. Límite de Eddington -----------------------------------")
    for m_sun in [10.0, 4.3e6, 4.3e9, 1e6, 1e8]:
        print(f"  M={m_sun:10.3e} M_sun   L_Edd={eddington_lum(m_sun*M_SUN):.3e} W")

    # --- 6. BSW -------------------------------------------------------------
    print("\n--- 6. Energía de choque BSW (plateau quasi-extremo) ---------")
    for eps in [1e-2, 1e-3, 1e-4, 1e-5]:
        print(f"  eps=1-a*={eps:5.1e}  E_cm/2m~{bsw_gamma(eps):9.3e}  "
              f"crit: l_crit/M~{bsw_critical_angular_momentum(eps):8.3e}")

    # --- 7. Penrose single fission -----------------------------------------
    print("\n--- 7. Rendimiento de una fisión Penrose simple (plano) ------")
    for beta_frac in [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]:
        print(f"  v/c={beta_frac:5.2f}  E2/E0={penrose_yield(beta_frac*C):8.4f}")

    # --- 8. Pressure on mirrors --------------------------------------------
    print("\n--- 8. Presión de radiación sobre el espejo ------------------")
    m10 = 1e10 * M_SUN
    r_m = 1000.0 * G * m10 / C**2  # mirror at 1000 M (geometric units)
    for e_frac in [1e-2, 1e-1]:
        w = e_frac * rot_energy(m10, 0.998)
        p = mirror_stress(w, r_m, m10)
        print(f"  W={e_frac:4.1e}*(M c^2)*29%  W={w:.3e} J  "
              f"P={p:.3e} N/m^2 ({p/1e6:.1f} MPa)  "
              f"[r_m = 1000 M = {r_m:.2e} m]")

    # --- 9. Kardashev scale --------------------------------------------------
    print("\n--- 9. Escala de Kardashev ------------------------------------")
    k = lambda p: (math.log10(p / 1.0) - 6) / 10.0
    for label, p in [("humanidad actual", 2e13),
                     ("tipo I", 1e16),
                     ("Sol (tipo II)", R_SUN_LUM),
                     ("M87* BZ a B=1e12 T", b_z_power(0.002, 1e12, 4.3e9*M_SUN))]:
        print(f"  {label:<26s} P={p:10.3e} W   K={k(p):6.3f}")

    # --- LaTeX rows -----------------------------------------------------------
    if args.latex:
        print("\n" + "=" * 70)
        print("Filas LaTeX listas para copiar")
        print("=" * 70)
        print("Tabla de eficiencia:")
        for a in [0.5, 0.9, 0.99, 0.998, 1.0]:
            print(f"   ${{{a}}}$ & ${{{max_efficiency(a):.4g}}}$ \\\\\n")
        print("Tabla BZ (M=1e6 Msun):")
        mb = 1e6 * M_SUN
        for b in [1e9, 1e10, 1e11, 1e12, 4e12]:
            p = b_z_power(0.002, b, mb)
            print(f"   ${b:.0e}$ & ${p:.2e}$ \\\\\n")


if __name__ == "__main__":
    main()
