**Your shop is about level with last year. The clear drop was in Q3 (July to September), and Q4 has largely recovered.**

**The year.** Up to 20 December: 305,000 EUR, 6,100 orders, 215,000 visits. All of 2025 was 312,000 EUR, 6,240 orders, 208,000 visits. (Source: command `awk -F, 'NR>2{r+=$2;o+=$3;v+=$4}END{print r,o,v}' revenue.csv`: "305000 6100 215000"; revenue.csv: "2025-total,312000,6240,208000".)

At Q4's daily pace you would finish around 315,000 EUR, about 1% up. The last days of December may behave differently, so treat this as rough. (My inference. Command `awk 'BEGIN{print 305000+11*74000/81}'` gives about "315049".)

**The drop.** From Q2 to Q3, revenue fell 30.7%. It came half from fewer visits (-16.7%) and half from fewer visitors buying (conversion 3.0% to 2.5%, -16.8%). Order value stayed at 50 EUR. (Source: command `awk 'BEGIN{printf "Q2-Q3 rev %.1f%%, visits %.1f%%, conv %.1f%%\n",(61/88-1)*100,(48800/58600-1)*100,((1220/48800)/(1760/58600)-1)*100}'`: "Q2-Q3 rev -30.7%, visits -16.7%, conv -16.8%"; revenue.csv: "2026-Q3,61000,1220,48800".)

**Likely causes**
- **Fewer visits: no ads.** (notes.md: "July and August: no ads, budget used for the trade fair")
- **Fewer buyers: payment on invoice was gone.** (notes.md: "new checkout live, payment on invoice removed" and "11 ask where payment on invoice has gone")

These match in timing, which doesn't prove them. The new checkout itself or a normal summer dip could also play a part, and these quarterly figures can't separate them. (My inference, from notes.md and revenue.csv.)

**Q4.** Visits per day are back (653 against 644 in Q2), but revenue per day is still lower (914 against 967 EUR). Q4's total looks smaller partly because it only runs to 20 December. (Source: command `awk 'BEGIN{printf "visits/day Q2 %.0f Q4 %.0f; rev/day Q2 %.0f Q4 %.0f\n",58600/91,52900/81,88000/91,74000/81}'`: "visits/day Q2 644 Q4 653; rev/day Q2 967 Q4 914".)

The remaining gap is conversion: 2.8% in Q4 against 3.0% before. Invoice payment returned on 6 October, so the first days of the quarter don't explain much of it. It is worth checking the new checkout. (Source: notes.md: "6 October: payment on invoice back in the checkout"; command `awk -F, 'NR>1{printf "%s | %.2f EUR/order | %.2f%% conversion\n",$1,$2/$3,100*$3/$4}' revenue.csv`: "2026-Q4 (to 20 Dec) | 50.00 EUR/order | 2.80% conversion". The suggestion is my inference.)

If by "autumn" you meant something other than July to September, or want the causes tested properly, send me weekly or monthly figures, plus the same months of 2025.
