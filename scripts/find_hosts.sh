# find_hosts.sh  - lists files that mention the old host names
# usage: find_hosts.sh hosts.txt /path/to/scripts
set -euo pipefail
grep -rIn -F -f "$1" "$2" || echo "no matches"
