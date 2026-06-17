import numpy as np
import matplotlib.pyplot as plt
from scipy import stats, ndimage

DATA = 'LoSNLoS processed data/rx_power_dBm.csv'
WIN  = 100
FS   = 100

# some plotting defaults for LaTeX
plt.rcParams.update({
    'text.usetex' : True,
    'font.family' : 'serif',
    'font.size'   : 10,
    'axes.linewidth': 0.8,
})

r = np.loadtxt(DATA, delimiter=',')
t = np.arange(len(r)) / FS

L = ndimage.uniform_filter1d(r, WIN, mode='nearest')
s = r - L

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.3, 4.4), sharex=True)
fig.subplots_adjust(hspace=0.08)

ax1.plot(t, r, lw=0.5, color='steelblue', alpha=0.65, label=r'$r(t)$')
ax1.plot(t, L, lw=1.2, color='tomato',    label=r'$\hat{L}(t)$')
ax1.set_ylabel(r'Received power [dBm]')
ax1.legend(loc='lower right', fontsize=9, framealpha=0.9)
ax1.grid(lw=0.35)

ax2.plot(t, s, lw=0.5, color='steelblue')
ax2.axhline(0, color='tomato', lw=0.8, ls='--')
ax2.set_ylabel(r'Small-scale fading [dB]')
ax2.set_xlabel(r'Time [s]')
ax2.grid(lw=0.35)

fig.savefig('nb_time.pdf', bbox_inches='tight')
plt.close()

mu, sigma = L.mean(), L.std()
x = np.linspace(L.min() - 1, L.max() + 1, 600)

fig, ax = plt.subplots(figsize=(4.8, 3.4))
ax.hist(L, bins=60, density=True, color='steelblue', alpha=0.55,
        edgecolor='white', linewidth=0.3, label=r'Empirical')
ax.plot(x, stats.norm.pdf(x, mu, sigma), 'tomato', lw=1.6,
        label=rf'$\mathcal{{N}}(\mu={mu:.1f},\,\sigma^2={sigma**2:.2f})$')
ax.set_xlabel(r'Large-scale fading [dBm]')
ax.set_ylabel(r'PDF')
ax.legend(fontsize=9, framealpha=0.9)
ax.grid(lw=0.35)
fig.savefig('nb_largescale_hist.pdf', bbox_inches='tight')
plt.close()

print(f'Large-scale  mean={mu:.3f} dBm   var={sigma**2:.3f} dB²')

a = 10 ** (s / 20)

ray_p = stats.rayleigh.fit(a, floc=0)
ric_p = stats.rice.fit(a,     floc=0)
nak_p = stats.nakagami.fit(a, floc=0)

x_a = np.linspace(0, a.max() * 1.02, 600)

fig, ax = plt.subplots(figsize=(4.8, 3.4))
ax.hist(a, bins=80, density=True, color='steelblue', alpha=0.55,
        edgecolor='white', linewidth=0.3, label=r'Empirical')
ax.plot(x_a, stats.rayleigh.pdf(x_a, *ray_p), lw=1.5, color='tomato',
        label=r'Rayleigh')
ax.plot(x_a, stats.rice.pdf(x_a,     *ric_p), lw=1.5, color='seagreen',
        label=r'Rice')
ax.plot(x_a, stats.nakagami.pdf(x_a, *nak_p), lw=1.5, color='darkorange',
        label=r'Nakagami')
ax.set_xlabel(r'Small-scale amplitude $a$')
ax.set_ylabel(r'PDF')
ax.legend(fontsize=9, framealpha=0.9)
ax.grid(lw=0.35)
fig.savefig('nb_smallscale_hist.pdf', bbox_inches='tight')
plt.close()

rice_K = ric_p[0] ** 2 / 2
print(f'Rice K-factor={rice_K:.3f}')
nak_m  = nak_p[0]
print(f'Nakagami m={nak_m:.3f}')
