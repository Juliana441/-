#!/usr/bin/env bash
ps aux > homework01/data/processes.txt
{ echo "== wc -l =="; wc -l < homework01/data/processes.txt
  echo "== head -n 7 =="; head -n 7 homework01/data/processes.txt
  echo "== tail -n 7 =="; tail -n 7 homework01/data/processes.txt; } > homework01/reports/process_summary.txt
df -h  > homework01/reports/disk.txt
du -sh ~ >> homework01/reports/disk.txt
pwd     >> homework01/reports/disk.txt
find ~ -name "processes.txt" > homework01/reports/found.txt
cp -r homework01 homework01_copy
rm -rf homework01_copy/backup
mv homework01_copy homework01_check
grep "$USER" homework01/data/processes.txt > homework01/reports/user_lines.txt   || true
grep "bash"  homework01/data/processes.txt > homework01/reports/bash_lines.txt   || true
grep "python" homework01/data/processes.txt > homework01/reports/python_lines.txt || true
grep -v "root" homework01/data/processes.txt > homework01/reports/no_root_lines.txt || true
grep -c "$USER" homework01/data/processes.txt > homework01/reports/user_count.txt || true
history > homework01/commands.txt || true
