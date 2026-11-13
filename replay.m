% Regenerate the 80 nanotube diameters of Fig. 3c in PMC12462456 (Nature Communications 2025,
% doi 10.1038/s41467-025-63333-1) from seed 42. Runs in MATLAB and GNU Octave: MATLAB's rng(42)
% stream is NumPy's RandomState(42); Octave loads that state from mt19937_seed42_state.txt.
%
% Recipe: for each bin centre c (20 nm ... 90 nm, in column order) with Counts n:
%   values = (c - 5) + 10 * rand(n, 1), printed to 1 decimal.
% The two 90 nm cells M5 and M6 do not reproduce; they are excluded from the claimed count (see README).

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed42_state.txt'));
else
  rng(42);
end
centres = [20 30 40 50 60 70 80 90];
ok = 0; n = 0;
pub = [18.7]';
g = (20 - 5) + 10 * rand(1, 1);
k = round(pub * 10) == round(g * 10);
fprintf('20 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [34.5, 32.3, 31, 26.6, 26.6]';
g = (30 - 5) + 10 * rand(5, 1);
k = round(pub * 10) == round(g * 10);
fprintf('30 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [35.6, 43.7, 41, 42.1, 35.2, 44.7, 43.3, 37.1, 36.8, 36.8, 38, 40.2, 39.3, 37.9, 41.1, 36.4]';
g = (40 - 5) + 10 * rand(16, 1);
k = round(pub * 10) == round(g * 10);
fprintf('40 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [47.9, 48.7, 49.6, 52.9, 47, 50.1, 50.9, 45.5, 51.1, 46.7, 45.7, 54.5, 54.7, 53.1, 48, 46, 51.8, 49.4, 46.2, 50, 45.3, 54.1, 47.6, 51.6]';
g = (50 - 5) + 10 * rand(24, 1);
k = round(pub * 10) == round(g * 10);
fprintf('50 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [58.1, 60.2, 60.5, 56.8, 64.7, 62.8, 64.4, 63.9, 61, 64.2, 55.9, 57, 55.5, 58.3, 58.9, 57.7, 63.3]';
g = (60 - 5) + 10 * rand(17, 1);
k = round(pub * 10) == round(g * 10);
fprintf('60 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [68.6, 67.8, 70.4, 66.4, 73, 65.7, 74.9, 72.7, 67]';
g = (70 - 5) + 10 * rand(9, 1);
k = round(pub * 10) == round(g * 10);
fprintf('70 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [75.1, 83.2, 82.1]';
g = (80 - 5) + 10 * rand(3, 1);
k = round(pub * 10) == round(g * 10);
fprintf('80 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

pub = [93.3, 91.7, 85.7, 88.6, 86.2]';
g = (90 - 5) + 10 * rand(5, 1);
k = round(pub * 10) == round(g * 10);
k(1:2) = [];   % M5 and M6: listed as not reproduced
fprintf('90 nm: %d of %d claimed values reproduced\n', nnz(k), numel(k));
ok = ok + nnz(k); n = n + numel(k);

fprintf('\n%d of %d claimed values reproduced in MATLAB/Octave (2 further cells not reproduced, see README).\n', ok, n);
