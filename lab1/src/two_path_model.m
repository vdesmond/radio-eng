function PRx = two_path_model(d, PTx, GTx, GRx, hTx, hRx, fc)
% two-path model without the large distance approximation
%
% inputs:
%   d    - distance (m)
%   PTx  - transmit power (W)
%   GTx  - transmit antenna gain (linear)
%   GRx  - receive antenna gain (linear)
%   hTx  - transmit antenna height above sea level (m)
%   hRx  - receive antenna height above sea level (m)
%   fc   - carrier frequency (Hz)
%
% output:
%   PRx  - received power (W)

c0 = 3e8;
lambda = c0 / fc;
delta_phi = 2*pi*fc/c0 * (2*hTx*hRx ./ d);

E1m_sq = PTx * GTx / (4*pi);
Etot_sq = E1m_sq ./ d.^2 .* ((1 - cos(delta_phi)).^2 + sin(delta_phi).^2);

Ae = GRx * lambda^2 / (4*pi);
PRx = Etot_sq * Ae;

end
