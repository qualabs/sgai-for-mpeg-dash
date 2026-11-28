#!/bin/sh
# run.sh NAME [--reference DIR] [--class C] SELECTOR...   (one run; summary to logs/NAME.txt, full log under logs/NAME/)
set -u
cd "$(dirname "$0")/../../../../.."
E=.project/phases/12-reference-player-fixes/tasks/T-03
name=$1; shift
mkdir -p $E/logs/$name
{ echo "\$ python3 bin/check-dash-conformance.py --behaviour --concurrency 1 --log-dir $E/logs/$name $*"; uptime;
  python3 bin/check-dash-conformance.py --behaviour --concurrency 1 --log-dir $E/logs/$name "$@"; echo "exit $?"; uptime; } > $E/logs/$name.txt 2>&1
