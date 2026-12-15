# TCP Portal: content notes

Source for `project-tcp-portal.html`. Update here first, then the page.

## Facts
- **Product:** TCP Portal, https://portal.talentconnectplus.edu.vn/
- **Client:** Talent Connect Plus (TCP), executive leadership development (C-Sherpa mentoring programmes)
- **Year:** 2026
- **Role:** UI/UX Designer
- **Type:** internal company web app ("Internal Company Portal")
- **Roles:** employee, manager (line approver), HR (admin)

## What it does
- Staff request **leave**, register **OT** and **WFH**
- Line manager approves or rejects with a reason; HR runs approval queues, departments, permissions, accounts
- OT → comp leave (from the HR brief): 8 OT hours = 1 comp day, rounded to 30 min, previewed before sending, added on approval, expires after the lunar year, oldest days used first
- Leave types: annual, comp OT, bereavement, wedding, unpaid
- HR posts **policies** and **company events**
- Access: sign in with work email; new staff send a **registration request** that an admin approves; forgot-password flow
- Password rule shown inline: at least 8 characters, upper and lower case, a number; show-password toggle

## Visual (from the live sign-in pages)
- Navy `#1F1F6D`, periwinkle `#8091FD`, surface `#F8F9FA`, slate `#94A3B8`
- Navy → periwinkle gradient background, white centred card
- Type: Inter

## Screenshots
- Source: `~/Downloads/TCP Portal 3/*.html` (latest design files, employee / manager / HR pages)
- Used: dashboard-employee, ot-employee, leave-manager, dashboard-hr, policy-employee → `assets/projects/tcp-portal/`
- announce-employee: captured from a copy with colleagues' names swapped for sample names (Hà Nguyễn, Lan Trần, Mai Phương, Minh Khoa, Bảo An, Hoàng Vy)
- OT calendar: captured from a copy with sample OT entries added for June 2026

## Still needed
- Anything inside the portal beyond the sign-in pages was not viewed (needs login): confirm request statuses, approval steps and announcement layout
