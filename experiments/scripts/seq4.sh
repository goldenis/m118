export PATH=$HOME/.local/bin:/usr/local/go/bin:$HOME/.cargo/bin:$PATH
cd /opt/ditto118/ditto-subnet
set -a
. miners/dittobench-starter-kit/.env
set +a
for seed in 777000111 1050342370344590698; do
  rm -rf /opt/ditto118/art4_$seed; mkdir -p /opt/ditto118/art4_$seed
  uv run ditto practice --run-size medium --seed $seed --gates --keep-artifacts /opt/ditto118/art4_$seed --report /opt/ditto118/r4_$seed.json > /opt/ditto118/r4_$seed.log 2>&1
done
