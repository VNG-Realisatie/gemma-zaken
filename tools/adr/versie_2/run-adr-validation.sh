#!/usr/bin/env bash

set -uo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
validation_output="$script_dir/adr-output.txt"
summary_output="$script_dir/adr-output-summary.md"
status=0

if ! bash "$script_dir/validate-don-adr.sh"; then
    status=1
fi

if python3 "$script_dir/summarize_adr_output.py" "$validation_output" -o "$summary_output"; then
    if ! cat "$summary_output"; then
        status=1
    fi
else
    status=1
fi

exit "$status"
