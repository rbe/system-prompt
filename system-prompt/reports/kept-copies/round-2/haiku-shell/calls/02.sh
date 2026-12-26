cd PROJECT && cat > orders.json <<'EOF'
[
  {"id": 1, "customer": "Brandt", "status": "open", "total": 40.0},
  {"id": 2, "customer": "Zimmer", "status": "paid", "total": 15.5},
  {"id": 3, "customer": "Aydin", "status": "paid", "total": 99.9},
  {"id": "sum", "total": 155.4}
]
EOF