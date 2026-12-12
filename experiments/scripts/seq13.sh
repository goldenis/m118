export PATH=$HOME/.local/bin:/usr/local/go/bin:$HOME/.cargo/bin:$PATH
cd /opt/ditto118/ditto-subnet
set -a
. miners/dittobench-starter-kit/.env
set +a
seed=1050342370344590698
rm -rf /opt/ditto118/art13; mkdir -p /opt/ditto118/art13
uv run ditto practice --run-size full --seed $seed --gates --keep-artifacts /opt/ditto118/art13 --report /opt/ditto118/r13_full.json > /opt/ditto118/r13_full.log 2>&1
echo DONE >> /opt/ditto118/r13_full.log
