#!/bin/bash

# Autarkis Launch Script
# Runs Autarkis from the current directory

cd "$(dirname "$0")"

# Try to use the installed autarkis command first
if command -v autarkis &> /dev/null; then
    exec autarkis "$@"
else
    # Fall back to running directly with Python
    exec python3 -m autarkis.gui "$@"
fi



