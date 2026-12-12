export PATH=$HOME/.local/bin:/usr/local/go/bin:$HOME/.cargo/bin:$PATH
cd /opt/ditto118/ditto-subnet
set -a
. miners/dittobench-starter-kit/.env
set +a
for seed in 777000111 1050342370344590698; do
  DITTOBENCH_JEV_NOTES=8 DITTOBENCH_JEV_NOTE_CHARS=400 uv run ditto practice --run-size medium --seed $seed --report /opt/ditto118/r3_old_$seed.json > /opt/ditto118/r3_old_$seed.log 2>&1
  uv run ditto practice --run-size medium --seed $seed --report /opt/ditto118/r3_new_$seed.json > /opt/ditto118/r3_new_$seed.log 2>&1
done
