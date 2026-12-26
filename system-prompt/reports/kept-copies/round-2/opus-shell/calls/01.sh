cd PROJECT && set -e
sed -i 's/^- \[ \] Call the printer$/- [x] Call the printer/' todo.md
echo '- [ ] Buy stamps' >> todo.md
sed -i -e '/"id": 3,/{s/"status": "open"/"status": "paid"/;s/}$/},/}' -e 's/^]$/  {"id": "sum", "total": 155.4}\n]/' orders.json
sed -i 's/\bcalc\b/gross_price/g' shop.py test_shop.py
{ echo 'name,team,room,phone'; tail -n +2 staff.csv | LC_ALL=C sort -t, -k1,1 | sed 's/$/,/'; } > staff.tmp && mv staff.tmp staff.csv
sed -i '/error/!d' log.txt
cat notes/tuesday.txt >> notes/monday.txt
printf '%s\n' '# FAQ' '' '## Returns' '' 'You can return goods for 14 days.' '' '## Delivery' '' 'We deliver in 3 days.' > faq.md
sed -i -e 's/4\.50/4.80/' -e 's/6\.00/6.30/' -e 's/1\.20/1.50/' menu.yaml
sed -i 's/$/\r/' log.txt
sed -i '1i Internal use only' faq.md todo.md