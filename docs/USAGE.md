# Usage

Initialize people, then add items in the order that matches shares. Use `summary` to see net positions (positive = should receive money; negative = owes).

Examples:

```
bill-split add-person Alice
bill-split add-person Bob
bill-split add-item "Lunch" 24.00 --paid-by Alice --split 1,1
bill-split summary
```

