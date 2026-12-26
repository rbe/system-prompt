cd PROJECT && cp -r . /tmp/opus-free-orig &&
sed -i 's/12 January 2027/19 January 2027/' agenda.md &&
awk -F, -v OFS=, 'NR>1{$2=sprintf("%.2f",$2*1.05)}1' prices.csv > prices.tmp && mv prices.tmp prices.csv &&
sed -i '/<footer>/s/2025/2026/' site/*.html &&
sed -i -e 's/"timeout": 10/"timeout": 30/' -e '/"debug":/d' config.json &&
LC_ALL=C sort -u -o guests.txt guests.txt &&
sed -i 's/Sundholm GmbH/Sundholm AG/g' letters/*.txt &&
sed -i 's/^port = .*/port = 9090/' settings.ini &&
cat > report.md <<'EOF'
# Survey

In October, 84 of 120 customers answered (70 percent).
Most like the shop.
Delivery is the weak point and was named most often: 31 customers waited longer than a week. We should look at it.
EOF
diff -r /tmp/opus-free-orig .; python3 -Im json.tool config.json; wc -w report.md
