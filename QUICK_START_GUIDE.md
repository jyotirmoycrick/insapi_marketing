# Quick Start Guide - Partial Payments & Expenses

## 🎯 Partial Payments - How to Use

### Recording Multiple Payments for One Invoice

**Example: Client owes ₹2000, pays in two installments**

#### Step 1: Create or Open Invoice
1. Go to **Invoices** page
2. Open an existing invoice or create a new one
3. Make sure the invoice is saved (not in draft mode)

#### Step 2: Record First Payment
1. Scroll down to **Payment History** section
2. Click **"Add Payment"** button
3. Fill in the form:
   ```
   Amount: 1000
   Payment Date: 2026-05-03
   Method: UPI
   Notes: First installment (optional)
   ```
4. Click **"Record Payment"**

**Result:**
- ✅ Payment of ₹1000 recorded for May 3rd
- ✅ May 3rd revenue increases by ₹1000
- ✅ Invoice shows: ₹1000 paid, ₹1000 balance
- ✅ Payment appears in history with date and method

#### Step 3: Record Second Payment
1. Click **"Add Payment"** again
2. Fill in the form:
   ```
   Amount: 1000
   Payment Date: 2026-05-05
   Method: Bank Transfer
   Notes: Final payment (optional)
   ```
3. Click **"Record Payment"**

**Result:**
- ✅ Payment of ₹1000 recorded for May 5th
- ✅ May 5th revenue increases by ₹1000
- ✅ Invoice shows: ₹2000 paid, ₹0 balance
- ✅ Invoice status automatically changes to "Paid"
- ✅ Both payments visible in history

### Viewing Payment History

In the invoice editor, you'll see:

```
Payment History
2 payments · ₹2,000 paid · ₹0 balance

┌─────────────────────────────────────────┐
│ ₹1,000  [UPI]                           │
│ May 3, 2026 · First installment         │
│                                    [🗑️] │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ ₹1,000  [Bank]                          │
│ May 5, 2026 · Final payment             │
│                                    [🗑️] │
└─────────────────────────────────────────┘

Total Invoice:  ₹2,000
Total Paid:     ₹2,000
Balance Due:    ₹0
```

### Dashboard View

The dashboard will show:

**Daily Revenue (May 3rd):**
- Includes the ₹1,000 payment from that day

**Daily Revenue (May 5th):**
- Includes the ₹1,000 payment from that day

**Monthly Revenue (May):**
- Includes both payments = ₹2,000 total

**Partial Payments KPI:**
- Shows count of invoices with partial payments
- Shows total remaining balance across all partial payments

---

## 💰 Expenses - How to Use

### Recording Business Expenses

#### Step 1: Navigate to Expenses
1. Click **"Expenses"** in the sidebar (between Payments and Credits)

#### Step 2: Add New Expense
1. Click **"Add Expense"** button
2. Fill in the form:
   ```
   Client: (optional) Select if expense is client-related
   Project: (optional) Select if expense is project-related
   Category: Choose from:
     - Travel
     - Software
     - Materials
     - Equipment
     - Utilities
     - Other
   Description: "Adobe Creative Cloud subscription"
   Amount: 1699
   Date: 2026-05-01
   Receipt URL: (optional) Link to receipt/invoice
   Status: Pending
   Notes: (optional) Additional details
   ```
3. Click **"Create"**

#### Step 3: Track Expense Status
Update expense status as it progresses:
- **Pending** → Expense recorded, awaiting approval
- **Approved** → Expense approved, awaiting reimbursement
- **Reimbursed** → Expense has been reimbursed

### Viewing Expense Summary

The Expenses page shows:

```
┌─────────────────┬─────────────────┬─────────────────┬─────────────────┐
│ Total Expenses  │ Pending         │ Approved        │ Reimbursed      │
│ ₹15,450         │ ₹5,200          │ ₹3,500          │ ₹6,750          │
└─────────────────┴─────────────────┴─────────────────┴─────────────────┘
```

### Filtering Expenses
Click filter buttons to view:
- **All** - All expenses
- **Pending** - Awaiting approval
- **Approved** - Approved but not reimbursed
- **Reimbursed** - Completed expenses

### Dashboard Integration

The dashboard shows:

**Expenses KPI Card:**
```
Expenses
₹15,450
₹5,200 pending
```

---

## 📊 Dashboard Overview

### New KPI Cards

**1. Partial Payments**
```
Partial Payments
₹8,500
3 payments in progress
```
Shows invoices that are partially paid with remaining balance.

**2. Expenses**
```
Expenses
₹15,450
₹5,200 pending
```
Shows total expenses and pending reimbursements.

### Revenue Tracking

**Daily Revenue:**
- Shows all payments received TODAY (regardless of invoice date)
- Includes partial payments made today

**Weekly Revenue:**
- Shows all payments received THIS WEEK
- Includes all partial payments from the week

**Monthly Revenue:**
- Shows all payments received THIS MONTH
- Includes all partial payments from the month

---

## 🔄 Common Workflows

### Workflow 1: Client Pays in Installments

1. **Create invoice** for ₹10,000
2. **Client pays ₹3,000** on May 1st
   - Record payment: ₹3,000 on May 1st
   - Balance: ₹7,000
3. **Client pays ₹4,000** on May 10th
   - Record payment: ₹4,000 on May 10th
   - Balance: ₹3,000
4. **Client pays ₹3,000** on May 20th
   - Record payment: ₹3,000 on May 20th
   - Balance: ₹0 (Paid in Full)

**Revenue Impact:**
- May 1st: +₹3,000
- May 10th: +₹4,000
- May 20th: +₹3,000
- May Total: ₹10,000

### Workflow 2: Track Project Expenses

1. **Create project** "Website Redesign"
2. **Record expenses** as they occur:
   - May 1: Stock photos - ₹2,000
   - May 5: Domain renewal - ₹1,200
   - May 10: Hosting - ₹3,500
3. **Link expenses to project** for profitability tracking
4. **Update status** as expenses are approved/reimbursed
5. **Calculate profit**: Project revenue - Project expenses

### Workflow 3: Monthly Reconciliation

1. **Go to Dashboard** to see monthly revenue
2. **Go to Expenses** to see monthly expenses
3. **Calculate net income**: Revenue - Expenses
4. **Export data**:
   - Payments: `/reports/payments.csv`
   - Expenses: `/reports/expenses.csv`
5. **Import to accounting software** for tax filing

---

## 💡 Pro Tips

### Partial Payments
- ✅ Always use the actual payment date, not the invoice date
- ✅ Add notes to track payment method details (transaction ID, check number, etc.)
- ✅ Use different payment methods to track how clients prefer to pay
- ✅ Delete and re-add if you make a mistake (balance auto-recalculates)

### Expenses
- ✅ Record expenses immediately to avoid forgetting
- ✅ Link expenses to clients/projects for accurate profitability
- ✅ Use receipt URL to store digital copies of receipts
- ✅ Update status regularly to track reimbursement pipeline
- ✅ Filter by category to understand spending patterns

### Dashboard
- ✅ Check daily revenue each morning to track cash flow
- ✅ Monitor partial payments to follow up with clients
- ✅ Track expenses vs revenue for profitability
- ✅ Use the revenue trend chart to spot patterns

---

## 🚨 Troubleshooting

### "Payment not showing in revenue"
**Solution:** Make sure the payment has a `paid_at` date set. Revenue is calculated based on the payment date, not the invoice date.

### "Balance not updating"
**Solution:** The balance auto-calculates from all payments. Try refreshing the page. If issue persists, check that payments are linked to the correct invoice.

### "Can't add payment to draft invoice"
**Solution:** Save the invoice first. Payments can only be added to saved invoices (not drafts).

### "Expense not showing in dashboard"
**Solution:** Refresh the dashboard. Expenses are included in the total immediately after creation.

---

## 📱 Mobile Usage

All features work on mobile:
- ✅ Add payments on the go
- ✅ Record expenses immediately
- ✅ View dashboard metrics
- ✅ Check payment history

---

## 🎓 Video Tutorial (Coming Soon)

Watch a 5-minute video showing:
1. Creating an invoice
2. Recording multiple partial payments
3. Tracking expenses
4. Viewing dashboard metrics

---

## 📞 Support

Need help? Check:
- This guide
- Implementation documentation
- In-app tooltips
- Contact support

---

**Last Updated:** May 13, 2026
**Version:** 1.0
