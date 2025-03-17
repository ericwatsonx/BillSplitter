#!/usr/bin/env bash
set -euo pipefail

bill-split add-person Alice
bill-split add-person Bob
bill-split add-item "Pizza" 32.40 --paid-by Alice --split 1,1
bill-split add-item "Drinks" 12.00 --paid-by Bob --split 1,1
bill-split summary

