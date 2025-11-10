#!/bin/bash

# This script activates the local Python virtual environment
# and then passes all of its arguments to the make command.

# Activate the virtual environment
source .venv/bin/activate

# Run the make command with whatever arguments were passed to this script
make "$@"
