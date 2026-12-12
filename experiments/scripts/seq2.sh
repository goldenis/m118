export PATH=$HOME/.local/bin:/usr/local/go/bin:$HOME/.cargo/bin:$PATH
cd /opt/ditto118/ditto-subnet
export DITTOBENCH_JEV_OFFER_K=6
uv run ditto practice --run-size medium --seed 777000111 --report /opt/ditto118/e2_s2.json > /opt/ditto118/e2_s2.log 2>&1
uv run ditto practice --run-size medium --seed 1050342370344590698 --report /opt/ditto118/e2_sA.json > /opt/ditto118/e2_sA.log 2>&1
