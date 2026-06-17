%% Task 1 - we read the data and plot horizontal -vs- vertical polarization
load('rssi_distance_omni_boat.mat');

figure('Position', [100 100 1200 800]);
plot(d1, rssi1, 'LineWidth', 1, 'DisplayName', 'Horizontal polarization');
hold on;
plot(d2, rssi2, 'LineWidth', 1, 'DisplayName', 'Vertical polarization');
xlabel('Distance (km)', 'FontSize', 12, 'Interpreter', 'latex');
ylabel('RSSI (dBm)', 'FontSize', 12, 'Interpreter', 'latex');
title('RSSI vs Distance', 'FontSize', 14, 'Interpreter', 'latex');
lgd = legend('Location', 'northwest', 'Interpreter', 'latex');
grid on;
disableDefaultInteractivity(gca);
exportgraphics(gcf, 'task1_rssi_vs_distance.pdf', 'ContentType', 'vector');

%% Task 2 - we plot the received power based on two_path_model function on top of the measurement data.
fc  = 5.6e9;
PTx = 10^(23/10) * 1e-3;   % 23 dBm (to W)
GTx = 10^(23/10);          % javelin antenna: 23 dBi
GRx = 10^(12/10);          % omni antenna: 12 dBi
hTx = 25;                  % access point on land: 25m
hRx = 3;                   % slave on boat: 3m

d_min = min(min(d1), min(d2)) * 1000;
d_max = max(max(d1), max(d2)) * 1000;
d_m = linspace(d_min, d_max, 5000);
PRx = two_path_model(d_m, PTx, GTx, GRx, hTx, hRx, fc);
PRx_dBm = 10*log10(PRx / 1e-3); % (for dBm)

figure('Position', [100 100 1200 800]);
plot(d1, rssi1, 'LineWidth', 1, 'DisplayName', 'Horizontal polarization');
hold on;
plot(d2, rssi2, 'LineWidth', 1, 'DisplayName', 'Vertical polarization');
plot(d_m/1000, PRx_dBm, 'LineWidth', 1.5, 'DisplayName', 'Two-path model');
xlabel('Distance (km)', 'FontSize', 12, 'Interpreter', 'latex');
ylabel('RSSI / Received Power (dBm)', 'FontSize', 12, 'Interpreter', 'latex');
title('RSSI vs Distance with Two-Path Model', 'FontSize', 14, 'Interpreter', 'latex');
lgd = legend('Location', 'northwest', 'Interpreter', 'latex');
grid on;
disableDefaultInteractivity(gca);
exportgraphics(gcf, 'task2_rssi_two_path_model.pdf', 'ContentType', 'vector');

%% Task 3 - we find the maximum range of one cell for the lowest and the highest MCS
M   = 10;

% from the javelin datasheet
sens_MCS0  = -97;  % MCS0 (15 Mbps)
sens_MCS15 = -74;  % MCS15 (300 Mbps);

d_MCS0 = max_range(PTx, GTx, GRx, hTx, hRx, sens_MCS0, M);
d_MCS15 = max_range(PTx, GTx, GRx, hTx, hRx, sens_MCS15, M);

fprintf('Maximum range for MCS0: %.4f km\n', d_MCS0 / 1000);
fprintf('Maximum range for MCS15: %.4f km\n', d_MCS15 / 1000);
