#!/bin/sh
# Download Census Bureau historical household tables HH-6 (average size, 1940-) and HH-4 (households by size, 1960-) into archive/.
set -eu
mkdir -p "$(dirname "$0")/../archive"
cd "$(dirname "$0")/../archive"
for t in hh6 hh4; do
  curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o $t.xls \
    https://www2.census.gov/programs-surveys/demo/tables/families/time-series/households/$t.xls
done
