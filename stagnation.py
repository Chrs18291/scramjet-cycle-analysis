"""
Stagnation properties calculator

Computes total temperature and pressure of air given freestream Mach
number, temperature, and pressure. Foundation for compressible flow analysis. 
"""

def stagnation_properties(mach, T_inf, P_inf, gamma=1.4):
    """
    Calculate stagnation temperature and pressure.
    Parameters
    ----------
    mach : float
        Freestream Mach number (dimensionless)
    T_inf : float
        Freestream static temperature in Kelvin
    P_inf : float
        Freestream static pressure in pascals
    gamma : float, optional
        Ratio of specific heats, default 1.4 for air

    Returns
    -------
    T_0 : float
        Stagnation temperature in Kelvin
    P_0 : float
        Stagnation pressure in Pascals
    """
    # Compressibility factor: appears in both T0 and P0 equations
    factor = 1 + (gamma - 1) / 2 * mach**2

    # Stagnation temperature
    T_0 = T_inf * factor
    
    # Stagnation pressure
    P_0 = P_inf * factor**(gamma / (gamma - 1))

    return T_0, P_0


if __name__ == "__main__":
    # Test case 1: Mach 3 at sea level
    # Standard atmosphere values:
    T_atm = 288.15  # Kelvin
    P_atm= 101325   # Pascals
    M = 3.0

    T0, P0 = stagnation_properties(M, T_atm, P_atm)

    print(f"At Mach {M}, at sea level:")
    print(f"  Stagnation temperature: {T0:.1f} K")
    print(f"  Stagnation pressure:    {P0/1e6:.2f} MPa")

    # Test case 2: Mach 8 at 30 km altitude
    # Standard atmosphere values:
    T_atm = 226.5 # Kelvin
    P_atm = 1197   # Pascals
    M = 8.0

    T0, P0 = stagnation_properties(M, T_atm, P_atm) 

    print(f"At Mach {M}, altitude 30 km:")
    print(f" Stagnation temperature: {T0:.1f} K")
    print(f" Stagnation pressure: {P0/1e6:.2f} MPa")