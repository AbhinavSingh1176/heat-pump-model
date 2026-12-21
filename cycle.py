from CoolProp.CoolProp import PropsSI

# an ideal R134a refrigeration cycle between 0.14 and 0.8 MPa with 0.05 kg/s of refrigerant.
fluid = 'R134a'
p_low, p_high = 0.14e6, 0.8e6   # in Pa
m_dot = 0.05                    # in kg/s

# State 1: saturated vapor leaving the evaporator (low pressure)
h1 = PropsSI('H', 'P', p_low, 'Q', 1, fluid)
s1 = PropsSI('S', 'P', p_low, 'Q', 1, fluid)
# State 2s: ideal compressor, same entropy, high pressure
h2s = PropsSI('H', 'P', p_high, 'S', s1, fluid)
# State 3: saturated liquid leaving the condenser (high pressure)
h3 = PropsSI('H', 'P', p_high, 'Q', 0, fluid)
# State 4: expansion valve keeps enthalpy the same
h4 = h3

q_evap = h1 - h4
w_comp = h2s - h1
q_cond = h2s - h3

print(f"Cooling:       {m_dot * q_evap / 1e3:.2f} kW")    # 7.18
print(f"Compressor:    {m_dot * w_comp / 1e3:.2f} kW")    # 1.81
print(f"Heat rejected: {m_dot * q_cond / 1e3:.2f} kW")    # 8.99
print(f"COP cooling: {q_evap / w_comp:.2f} | COP heating: {q_cond / w_comp:.2f}")  # 3.97 | 4.97