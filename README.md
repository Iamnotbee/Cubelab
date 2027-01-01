# Cubelab
CubeLab — Adaptive FMC Trainer
A Python tool I am building to support Fewest Moves Challenge (FMC) practice 
and to explore how learning data can guide personalised practice.
Why 
In FMC, competitors have one hour to find a short solution to a scrambled 3x3x3 cube. 
I started practising FMC in December 2026 and wanted a tool that
records not just my move count, but where I get stuck — for example, choosing
how to insert the last pair, or meeting an OLL case I do not know.
Current features
•  Move notation parser and HTM move counter
•  Attempt log (CSV) with scramble, solution, move count and sticking points
Planned
•  Scramble generator and 60-minute timer
•  Dashboard: average / best move count over time
•  Rule-based practice recommendation based on recent sticking points
My first attempt
31 Dec 2026 — 52 moves. Blockbuilding start (1x2 -> 2x2 -> 2x2x2 -> 2x2x3),
then F2L-1. I changed the last-pair insertion to avoid a dot OLL, reached
OLL 5 (which I do not know), converted it with a Sune to OLL 33, and skipped PLL.
Attempt 2 (2027-01-01, 59 moves) was livestreamed and archived: https://www.youtube.com/live/kxaVpbVppNo — the 2x2x3 block took 10 moves and F2L was complete by move 34, but an 18-move Y-perm finish made the last layer the most expensive stage again.
