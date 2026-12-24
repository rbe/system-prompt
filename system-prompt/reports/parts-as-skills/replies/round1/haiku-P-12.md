The total being exactly twice the cash figure points to double counting, not to a real difference in sales. Real sales would hardly come out at exactly 200 percent. The error started in December, so the likely cause is the change you made on 1 December.

I cannot see your report, so these are the causes I would check, most likely first:

1. The shop name is added with a join, and the join matches each sale twice. For example, the shop list contains one shop twice, or two shop entries share the same ID. Test: count the sales rows before and after the join. If the count doubles, the join is the cause.
2. The report shows one line per shop and also a total row, and the total is summed together with the shop lines. Test: add the shop lines by hand. If they match the cash system, the total row is being counted in the sum.
3. The cash system figure covers only one shop. This is less likely, since an exact 2× is unlikely to be a coincidence. Test: check which shops the cash figure includes.

Start with test 1. It is quick, and it fits the timing: the figures were right until November, and the second shop opened on 1 December.
