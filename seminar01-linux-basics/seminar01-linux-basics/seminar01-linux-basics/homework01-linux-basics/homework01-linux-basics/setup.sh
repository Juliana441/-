#!/usr/bin/env bash
mkdir -p homework01/{data,reports,backup,notes}
touch homework01/notes/README.txt
tree homework01 2>/dev/null || find homework01 -print | sort
