# makefun-csv-dedupe-node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cookie1122357/makefun-csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cookie1122357/makefun-csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for *Fastest CSV Dedupe Sprint in Node* on make.fun.

`main.py` writes a 985-character Node program to `/output/entry.txt`: reads the sole `/input/<id>.in`, header once unchanged, exact duplicate data rows removed (first occurrence, original order, Set + join), one trailing empty line ignored, CRLF handled, `/output/<id>.out` newline-terminated. A data row equal to the header is kept once. Tested on duplicates, header-as-data, trailing blanks, no trailing newline, CRLF, unicode, header-only, empty, and 500k rows (~0.5s).
