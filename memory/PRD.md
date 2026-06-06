# Insapi Marketing Workspace — PRD

## Original Problem Statement
All-in-one productivity, finance, task, invoice & client management OS for freelance video editors and creative agencies. Modules: Dashboard, Tasks (Kanban), Clients, Projects, Payments, **Credits (khata/ledger)**, Invoices (editable + PDF + WhatsApp + UPI QR), Analytics, Reports, Settings. AI-style local insights. INR-first. ₹1k daily / ₹30k monthly targets. No login. Local-first / Windows-packageable.

## Architecture
- Backend: FastAPI + embedded SQLite
- Frontend: React 19 + Tailwind + shadcn/ui + recharts
- PDF: ReportLab canvas with bundled FreeSans (₹ glyph)
- QR: `qrcode[pil]` — generates UPI deeplink QR for invoice balance
- AI-style helpers: local deterministic scoring and summaries
- Assets bundled locally: logo, FreeSans fonts
- Frontend fonts bundled via @fontsource (no CDN)
- Desktop packaging: Electron shell + PyInstaller backend in `/app/desktop/`

## What's Implemented (as of 2026-05-11)
- ✅ Sidebar nav (Dashboard, Tasks, Clients, Projects, Payments, Credits, Invoices, Analytics, Reports, Settings)
- ✅ Dashboard with KPIs, revenue trend, AI insights, forecast, streak
- ✅ Tasks Kanban with drag-drop + AI prioritization
- ✅ Clients, Projects, Payments — full CRUD
- ✅ Invoice editor with split-screen preview + live UPI QR in preview
- ✅ PDF generation matches preview pixel-for-pixel
- ✅ **UPI QR embedded in PDF + dynamic in editor preview** (auto-fills invoice balance)
- ✅ **Credit Ledger (Khata)**: per-client running tab combining invoices, payments, manual credits/refunds/advances
  - Summary view: all clients with billed / paid / credits / balance
  - Detail dialog: chronological entries with running balance
  - WhatsApp reminder for clients with pending dues
- ✅ **Excel / CSV import into Credits** with downloadable .xlsx template, auto-creates missing clients, reports row-level errors
- ✅ Analytics, Reports (CSV), Settings (org details, bank, UPI, GST, WhatsApp template)
- ✅ AI: insights, forecast, prioritize, summary
- ✅ **Desktop packaging scaffolding** at `/app/desktop/` (Electron + PyInstaller + GitHub Actions workflow ready)

## Recent Changes (v1.3 — 2026-05-11)
- 🆕 Excel/CSV import for Credits — `/api/credits/import` + downloadable `insapi-marketing-credits-template.xlsx`
- 🆕 Auto-create missing clients during import (`tags: ["imported"]`)
- 🆕 Smart column aliasing — accepts `client/name/customer`, `amount/value/inr`, `notes/remark`, etc.

## P0 Backlog
- [x] Embedded SQLite storage → zero external database dependency for desktop build
- [ ] Build and ship `Insapi-Marketing-Workspace-1.0.0-x64.exe` via GitHub Actions
- [ ] Client portal — read-only invoice link with "mark as viewed"

## P1 Backlog
- [ ] Recurring invoices (cron)
- [ ] File / deliverable uploads (object storage)
- [ ] Expense tracking + net profit calculator
- [ ] Push reminders for overdue invoices

## P2 Backlog
- [ ] Multi-currency support
- [ ] Team collaboration (roles)
- [ ] Subscription billing
- [ ] Watermarked preview delivery

## Test Credentials
N/A — no authentication.
