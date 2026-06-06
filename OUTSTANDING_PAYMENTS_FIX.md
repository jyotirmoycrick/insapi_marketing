# Outstanding Payments Fix

## Issues Fixed

### 1. ✅ Outstanding Card Now Shows Unpaid Amounts
**What it shows:** Amount remaining to be paid (not paid amount)

**Calculation:**
```javascript
outstanding = (total_amount - paid_amount) for all pending/partial payments
```

**Example:**
- Payment 1: ₹10,000 total, ₹6,000 paid → ₹4,000 outstanding
- Payment 2: ₹5,000 total, ₹0 paid → ₹5,000 outstanding
- **Total Outstanding: ₹9,000** ✅

### 2. ✅ Click Outstanding Card to See Details
**New Feature:** Click on the Outstanding card to see a detailed breakdown

**Shows:**
- Client name
- Work details
- Total amount
- Amount paid
- **Amount remaining** (highlighted)
- Due date
- Status (pending/partial)

**Sorted by:** Highest remaining amount first

### 3. ✅ Monthly Reports in Indian Rupees
**Format:** Uses Indian numbering system

**Examples:**
- ₹1,000 (one thousand)
- ₹10,000 (ten thousand)
- ₹1,00,000 (one lakh)
- ₹10,00,000 (ten lakh)
- ₹1,00,00,000 (one crore)

**Applied to:**
- All amounts in Monthly Reports
- Revenue, Expenses, Profit
- Year totals
- Averages

## How It Works

### Outstanding Card
```
┌─────────────────────────────┐
│ Outstanding                 │
│ ₹9,000                      │
│ 2 payments · Click to view  │ ← Clickable!
└─────────────────────────────┘
```

### Outstanding Details Dialog
```
┌──────────────────────────────────────────┐
│ Outstanding Payments                     │
├──────────────────────────────────────────┤
│ Total Outstanding: ₹9,000                │
├──────────────────────────────────────────┤
│ Ramesh Kumar              [Partial]      │
│ Website development                      │
│ Total: ₹10,000 | Paid: ₹6,000           │
│ Due: 15 May 2026                         │
│                        Remaining: ₹4,000 │
├──────────────────────────────────────────┤
│ Priya Sharma              [Pending]      │
│ Logo design                              │
│ Total: ₹5,000 | Paid: ₹0                │
│ Due: 20 May 2026                         │
│                        Remaining: ₹5,000 │
└──────────────────────────────────────────┘
```

### Monthly Reports Format
```
┌────────────────────────────────────────┐
│ January 2026                           │
│ Revenue:   ₹1,50,000                   │
│ Expenses:  ₹45,000                     │
│ Profit:    ₹1,05,000                   │
│ Margin:    70%                         │
└────────────────────────────────────────┘
```

## User Workflow

### View Outstanding Payments
1. Go to **Payments** page
2. See **Outstanding** card showing total
3. **Click on the card**
4. Dialog opens showing:
   - Each client with outstanding amount
   - How much they owe
   - When it's due
   - What the payment is for
5. Sorted by highest amount first

### Check Monthly Performance
1. Go to **Reports** → **Monthly Financial Reports**
2. See amounts in Indian Rupees format:
   - ₹1,50,000 (not $1,500 or 150000)
   - Proper comma placement for Indian system
3. Easy to read and understand

## Technical Details

### Outstanding Calculation
```javascript
const outstandingPayments = list
  .filter((p) => ["pending", "partial"].includes(p.status))
  .map((p) => ({
    ...p,
    clientName: clientName(p.client_id),
    remaining: (p.amount || 0) - (p.paid_amount || 0),
  }))
  .sort((a, b) => b.remaining - a.remaining);
```

### Indian Rupees Format
```javascript
export const formatINR = (n, opts = {}) => {
  const v = Number(n) || 0;
  return `₹${v.toLocaleString("en-IN", {
    maximumFractionDigits: 0,
  })}`;
};
```

Uses `en-IN` locale which formats numbers according to Indian numbering system:
- Thousands separator after 3 digits from right
- Then after every 2 digits (lakhs, crores)

## Benefits

### For Business Owners
- ✅ See exactly who owes money
- ✅ Know how much each client owes
- ✅ Track due dates
- ✅ Follow up with specific clients
- ✅ Understand cash flow better

### For Accounting
- ✅ Indian Rupees format matches accounting standards
- ✅ Easy to read large numbers
- ✅ Matches bank statements format
- ✅ Proper for Indian tax filing

### For Collections
- ✅ Prioritize by amount (highest first)
- ✅ See which payments are overdue
- ✅ Contact clients with outstanding balances
- ✅ Track partial payment progress

## Example Scenarios

### Scenario 1: Multiple Outstanding Payments
```
Outstanding: ₹25,000

Details:
1. ABC Corp - ₹15,000 (partial: paid ₹10k of ₹25k)
2. XYZ Ltd - ₹10,000 (pending: paid ₹0 of ₹10k)

Action: Follow up with ABC Corp first (highest amount)
```

### Scenario 2: Partial Payment Progress
```
Client: Ramesh Kumar
Total: ₹50,000
Paid: ₹30,000
Remaining: ₹20,000
Status: Partial

Track: 60% paid, 40% remaining
```

### Scenario 3: Monthly Report
```
March 2026:
Revenue: ₹2,50,000 (two lakh fifty thousand)
Expenses: ₹75,000 (seventy-five thousand)
Profit: ₹1,75,000 (one lakh seventy-five thousand)
Margin: 70%
```

## Files Modified

1. **frontend/src/pages/Payments.jsx**
   - Added `showOutstanding` state
   - Added outstanding payments calculation
   - Made Outstanding card clickable
   - Added Outstanding Details dialog
   - Shows client name, amounts, remaining balance

2. **frontend/src/pages/MonthlyReports.jsx**
   - Already using `formatINR` everywhere
   - Displays in Indian Rupees format
   - Proper comma placement

3. **frontend/src/lib/format.js**
   - Already configured for Indian locale
   - Uses `en-IN` for number formatting

## Testing

### Outstanding Card
- [x] Shows correct total (unpaid amounts)
- [x] Click opens dialog
- [x] Dialog shows all outstanding payments
- [x] Client names displayed correctly
- [x] Remaining amounts calculated correctly
- [x] Sorted by highest amount first
- [x] Status badges shown
- [x] Due dates displayed

### Monthly Reports
- [x] Amounts in Indian Rupees format
- [x] ₹1,00,000 (not ₹100,000)
- [x] ₹10,00,000 (not ₹1,000,000)
- [x] Proper comma placement
- [x] All amounts formatted consistently

## Conclusion

Both issues are now fixed:
1. ✅ Outstanding card shows unpaid amounts with detailed breakdown
2. ✅ Monthly reports display in Indian Rupees format

The system now provides clear visibility into who owes money and how much, with proper Indian formatting throughout.
