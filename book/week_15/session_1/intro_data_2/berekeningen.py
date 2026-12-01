A = 300*10 + 200*10

print('A =', A)

z_NC = 200*10*100/A
print('z_NC =', z_NC)

I_zz = 300*10**3/12 + 300*10*(z_NC)**2 + 10*200**3/12 + 200*10*(100-z_NC)**2
print('I_zz =', I_zz)

sigma = 10*3*1e6 * (100 - z_NC) / I_zz - 20000 / A
print('sigma =', sigma)

tau_V = 10e3 * 100*10*(150 - z_NC) / 10 / I_zz
print('tau_V =', tau_V)

tau_T = 10e3 * 150 * 5 / (0.5 * 1/3 * (200 + 300) * 10**3)
print('tau_T =', tau_T)

tau = tau_V - tau_T

sigma_1 = sigma / 2 + (sigma**2 / 4 + tau**2)**0.5
print('sigma_1 =', sigma_1)
sigma_2 = sigma / 2 - (sigma**2 / 4 + tau**2)**0.5
print('sigma_2 =', sigma_2)