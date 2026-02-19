#!/bin/bash
mkdir -p data/logs
echo "Starting Anza Intelligence Infrastructure..."
supervisord -c infrastructure/supervisor/supervisord.conf
