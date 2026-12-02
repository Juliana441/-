#!/usr/bin/env bash
mkdir -p task1/{data/{processed,raw},logs,results/{plots,tables},scripts,temp}
touch task1/scripts/analyze.sh
tree task1 2>/dev/null || find task1 -print | sort
