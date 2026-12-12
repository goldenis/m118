export PATH=$HOME/.local/bin:/usr/local/go/bin:$HOME/.cargo/bin:$PATH
cd /opt/ditto118/ditto-subnet
DITTOBENCH_JEV_NOTES=8 DITTOBENCH_JEV_NOTE_CHARS=400 uv run ditto practice --run-size medium --seed 777000111 --report /opt/ditto118/s2_old.json > /opt/ditto118/s2_old.log 2>&1
uv run ditto practice --run-size medium --seed 777000111 --report /opt/ditto118/s2_new.json > /opt/ditto118/s2_new.log 2>&1
