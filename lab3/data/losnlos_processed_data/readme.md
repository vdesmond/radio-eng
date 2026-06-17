This folder contains SRS channel measurements from the Firecell GEO-5G testbed at EURECOM.

# Pure LoS measurements 4TRPs

srsT_los1_ru3_181224.raw
srsT_los1_ru3_181224.raw
srsT_los1_ru3_181224.raw

# Pure NLoS Measurements 4TRPs

srsT_nlos0_ru3_181224.raw
srsT_nlos2_ru3_181224.raw
srsT_nlos3_ru3_181224.raw
srsT_nlos4_ru3_181224.raw

# Mixed LoS/NLoS data 4TRPs

srsT_4trp_los_nlos.raw

# example matlab code to open the data:

```matlab
num_trp = 4;
Nfft = 4096;
Ncp = 288;
fileID = fopen('srsT_los1_ru3_181224.raw');
IQ = fread(fileID,'int16');
I = IQ(1:2:end); % separate I
Q = IQ(2:2:end); % separate Q
I_Q = I+1j*Q; % Form a complex signal
h = reshape(I_Q,Nfft,num_trp,[]);
fclose(fileID); % close file

h2 = fftshift(h,1); %put the zero delay bin at index 0 
h2 = circshift(h2,Ncp/8,1); %right shift by 36 samples (1/8 of CP)
h2 = h2(1:Ncp,:,:); %truncate to Ncp

plot(abs(h2(:,1,1000))) %plot sample 1000
```

# Example python code to open the data

```python
def load_channel(data_dir,data_file,Nfft,N_rx):
	""" 
	  Load the channel impulse response from the data file.
    Parameters:
    --------------------------
      data_dir: str
         Patch to the directory containing the data.
      data_file : str
         File name.
      Nfft : int
         FFT size.
      N_rx : int
         Number of receive antennas.

    Returns
    ------------------------
    channel : ndarray
         channel impulse response, shape (Nfft,N_rx,N_measurements).
	"""
	# load dataset
	raw_t_data = os.path.join(data_dir,data_file)
	# read all int16 samples in one go
	srs_data = np.fromfile(raw_t_data, dtype=np.int16)
	# extract IQ samples
	i_component, q_component = srs_data[::2], srs_data[1::2]
	iq = i_component + 1j*q_component
	# finally reshape into (Nfft,N_rx, −1) to construct CIR
	channel = iq.reshape(Nfft,N_rx,-1,order='F')
	return channel


# Example of usage
data_dir = "/home/path/to/data"
data_file = "srsT_los1_ru3_181224.raw"
# Define parameters
N_rx = 4
Nfft = 4096
Ncp = 288
# Load the channel
h_shifted = load_channel(data_dir=data_dir,data_file=data_file,Nfft=Nfft,N_rx=N_rx)
h = np.fft.ifftshift(h_shifted,axes=0)

h2 = np.roll(h, Ncp//8, axis=0) # shift by Ncp/8
h2 = h2[0:Ncp,:,:] # truncate to Ncp

# Plot example
sample = 999
abs_h2 = np.abs(h2)
fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True)
axes = axes.ravel()
for ant in range(N_rx):
    axes[ant].plot(abs_h2[:, ant, sample])
    axes[ant].set_title(f'Antenna {ant + 1}')
    axes[ant].set_ylabel(r'$|h|$')
    axes[ant].grid(True)
plt.show()

```