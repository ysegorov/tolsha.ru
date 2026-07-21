#!/usr/bin/env bash

PYTHONPATH="$PYTHONPATH:$PWD" \
  wt develop \
  -c wt.toml \
  -c wt.util.toml \
  -c wt.ash.toml \
  -c wt.milk.toml \
  -c wt.black-polished.toml \
  -c wt.souvenirs.toml \
  -c wt.master.toml \
  -d \
  --port 9090
