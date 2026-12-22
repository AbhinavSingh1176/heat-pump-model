from CoolProp.CoolProp import PropsSI

def heat_pump(fluid='R1234yf', T_outdoor_C=0, T_supply_C=35,
              dT_evap=8, dT_cond=8, superheat=5, subcool=3, eta_isen=0.7):
    T_evap = T_outdoor_C + 273.15 - dT_evap
    T_cond = T_supply_C + 273.15 + dT_cond
    p_low  = PropsSI('P', 'T', T_evap, 'Q', 1, fluid)
    p_high = PropsSI('P', 'T', T_cond, 'Q', 0, fluid)

    h1  = PropsSI('H', 'P', p_low, 'T', T_evap + superheat, fluid)
    s1  = PropsSI('S', 'P', p_low, 'T', T_evap + superheat, fluid)
    h2s = PropsSI('H', 'P', p_high, 'S', s1, fluid)
    h2  = h1 + (h2s - h1) / eta_isen
    h3  = PropsSI('H', 'P', p_high, 'T', T_cond - subcool, fluid)
    h4  = h3

    q_evap, w_comp, q_cond = h1 - h4, h2 - h1, h2 - h3
    assert p_high > p_low and w_comp > 0
    assert abs(q_cond - q_evap - w_comp) < 1e-6 * q_cond

    return {'p_low': p_low, 'p_high': p_high,
            'cop_heating': q_cond / w_comp, 'cop_cooling': q_evap / w_comp}

r = heat_pump()
print(f"Low: {r['p_low']/1e5:.2f} bar | High: {r['p_high']/1e5:.2f} bar | COP heating: {r['cop_heating']:.2f}")