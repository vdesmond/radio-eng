function d_max = max_range(PTx, GTx, GRx, hTx, hRx, sensitivity_dBm, M_dB)
% max range using large-distance approximation
%
% inputs:
%   sensitivity_dBm - receiver sensitivity (dBm)
%   M_dB            - fading margin (dB)
%
% output:
%   d_max           - maximum range (m)

PRx_min = 10^((sensitivity_dBm + M_dB) / 10) * 1e-3;  % (in W)
d_max = (PTx * GTx * GRx * (hTx * hRx)^2 / PRx_min)^0.25;
end
