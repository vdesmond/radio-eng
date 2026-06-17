import numpy as np
import matplotlib.pyplot as plt

DATA_DIR = 'LoSNLoS processed data'
LOS_FILE  = 'srsT_los1_ru3_181224.raw'
NLOS_FILE = 'srsT_nlos0_ru3_181224.raw'

N_RX = 4
NFFT = 4096
NCP  = 288
FS   = 122.88e6

plt.rcParams.update({
    'text.usetex' : True,
    'font.family' : 'serif',
    'font.size'   : 10,
    'axes.linewidth': 0.8,
})


def load_channel(fname):
    raw = np.fromfile(f'{DATA_DIR}/{fname}', dtype=np.int16)
    iq  = raw[::2] + 1j * raw[1::2]
    h   = iq.reshape(NFFT, N_RX, -1, order='F')
    # we undo the FFT-shift, align CP and truncate to CP length
    h   = np.fft.ifftshift(h, axes=0)
    h   = np.roll(h, NCP // 8, axis=0)
    return h[:NCP]


def pdp(h):
    return np.mean(np.abs(h) ** 2, axis=2)


def channel_stats(p):
    """p: (NCP,) PDP for one antenna — returns (P_tot, tau_mean_ns, tau_rms_ns, Bc_kHz)"""
    tau  = np.arange(NCP) / FS
    P    = p.sum()
    t_mu = np.dot(tau, p) / P
    t_rm = np.sqrt(np.dot((tau - t_mu) ** 2, p) / P)
    Bc   = 1 / (5 * t_rm)
    return P, t_mu * 1e9, t_rm * 1e9, Bc * 1e-3 


def plot_pdp(p, label, fname):
    """p: (NCP, N_RX) linear PDP"""
    tau_us = np.arange(NCP) / FS * 1e6
    p_dB   = 10 * np.log10(p / p.max(axis=0))   # note: normalise per antenna

    fig, axes = plt.subplots(2, 2, figsize=(6.3, 4.4),
                             sharex=True, sharey=True)
    fig.subplots_adjust(hspace=0.12, wspace=0.1)

    for i, ax in enumerate(axes.ravel()):
        ax.plot(tau_us, p_dB[:, i], lw=0.9, color='steelblue')
        ax.set_ylim(-35, 3)
        ax.set_xlim(0, tau_us[-1])
        ax.set_title(rf'Antenna {i+1}', fontsize=10)
        ax.grid(lw=0.35)
        if i in (2, 3):
            ax.set_xlabel(r'Delay $\tau$ [$\mu$s]')
        if i in (0, 2):
            ax.set_ylabel(r'Norm.\ PDP [dB]')

    fig.suptitle(label, y=1.01)
    fig.savefig(fname, bbox_inches='tight')
    plt.close()


def report(p, tag):
    print(f'\n{tag}')
    print(f'  {"Ant":>4}  {"P_tot":>10}  {"tau_mean [ns]":>14}  '
          f'{"tau_rms [ns]":>13}  {"Bc [kHz]":>10}')
    rows = []
    for i in range(N_RX):
        P, tm, tr, bc = channel_stats(p[:, i])
        rows.append((P, tm, tr, bc))
        print(f'  {i+1:>4}  {P:>10.3e}  {tm:>14.2f}  {tr:>13.2f}  {bc:>10.1f}')
    means = np.mean(rows, axis=0)
    print(f'  {"avg":>4}  {means[0]:>10.3e}  {means[1]:>14.2f}  '
          f'{means[2]:>13.2f}  {means[3]:>10.1f}')


h_los  = load_channel(LOS_FILE)
p_los  = pdp(h_los)
plot_pdp(p_los,  r'LOS --- $\texttt{los1}$', 'wb_pdp_los.pdf')
report(p_los,  'LOS (los1)')

h_nlos = load_channel(NLOS_FILE)
p_nlos = pdp(h_nlos)
plot_pdp(p_nlos, r'NLOS --- $\texttt{nlos0}$', 'wb_pdp_nlos.pdf')
report(p_nlos, 'NLOS (nlos0)')
