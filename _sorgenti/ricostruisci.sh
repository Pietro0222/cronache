#!/bin/bash
# Ricostruzione completa: testi rivisti -> struttura -> carte -> grafica
set -e
cd /home/claude/rev
python3 -I unisci.py base_pre_revisione.html /tmp/u.html vol0_prologo vol1 vol2 vol3 vol4 vol5 vol6 vol7
python3 -I struttura.py /tmp/u.html /tmp/index_pre_ritocchi.html
cp /tmp/index_pre_ritocchi.html /home/claude/build/index_pre_ritocchi_rivista.html
cd /home/claude/build
cp /tmp/index_pre_ritocchi.html /home/claude/cronache/index.html
python3 ritocchi_post.py >/dev/null 2>&1
python3 /tmp/err2.py
python3 design_post.py /home/claude/cronache/index.html
