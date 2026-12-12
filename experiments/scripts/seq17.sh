export PATH=$HOME/.local/bin:/usr/local/go/bin:$HOME/.cargo/bin:$PATH
cd /opt/ditto118/ditto-subnet
set -a
. miners/dittobench-starter-kit/.env
set +a
seed=777000111
rm -rf /opt/ditto118/art17; mkdir -p /opt/ditto118/art17
DITTOBENCH_JEV_USAGE_LOG=/opt/ditto118/usage17.jsonl uv run ditto practice --run-size full --seed $seed --gates --keep-artifacts /opt/ditto118/art17 --report /opt/ditto118/r17_full.json > /opt/ditto118/r17_full.log 2>&1
echo DONE >> /opt/ditto118/r17_full.log
