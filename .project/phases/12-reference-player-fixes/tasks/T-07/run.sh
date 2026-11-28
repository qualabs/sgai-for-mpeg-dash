#!/bin/sh
# run.sh NAME ARGS...   one battery run; summary to logs/NAME.txt, full log under logs/NAME/.
# RAW=FILE keeps the browser record (--save-raw) outside the repo.
set -u
cd "$(dirname "$0")/../../../../.."
E=.project/phases/12-reference-player-fixes/tasks/T-07
name=$1; shift
mkdir -p $E/logs/$name
raw=""; [ -n "${RAW:-}" ] && raw="--save-raw $RAW"
{ echo "\$ python3 bin/check-dash-conformance.py --behaviour --concurrency 1 --log-dir $E/logs/$name $raw $*"; uptime;
  python3 -B bin/check-dash-conformance.py --behaviour --concurrency 1 --log-dir $E/logs/$name $raw "$@"; echo "exit $?"; uptime; } > $E/logs/$name.txt 2>&1
