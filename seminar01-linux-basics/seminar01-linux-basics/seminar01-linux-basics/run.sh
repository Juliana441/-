#!/usr/bin/env bash
ps aux > task1/data/processes.txt
{ echo "== wc -l =="; wc -l < task1/data/processes.txt
  echo "== head -n 5 =="; head -n 5 task1/data/processes.txt
  echo "== tail -n 5 =="; tail -n 5 task1/data/processes.txt; } > res.data
df -h > space.txt; du -sh ~ >> space.txt; pwd >> space.txt
find ~ -name "processes.txt" >> space.txt
cp -r task1 task1_copy
rm -rf task1_copy/{data,logs,results,scripts,temp}
mv task1_copy task1_copy_empty
{ echo "== \$USER =="; grep "$USER" task1/data/processes.txt || true
  echo "== bash ==";  grep "bash"   task1/data/processes.txt || true
  echo "== python =="; grep "python" task1/data/processes.txt || true
  echo "== no root =="; grep -v "root" task1/data/processes.txt || true
  echo "== count ==";  grep -c "$USER" task1/data/processes.txt || true; } > grep_commands.txt
history > commands.txt || true
