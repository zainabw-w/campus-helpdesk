# Campus Computer Lab Help Desk — Project Report

**Student:** Zainab Waseem (BSCS-C, 584820)  
**Repository:** [zainabw-w/campus-helpdesk](https://github.com/zainabw-w/campus-helpdesk)

---

## 1. Your Design and Why You Chose It

I kept the **Campus Computer Lab Help Desk** intentionally lightweight, readable, and easy to maintain:
* **Front-End (`index.html` + `style.css`):** A simple, clean static HTML/CSS guide served over HTTP (`localhost:8000`) explaining how to report broken PCs, printers, or network issues using fictional ticket IDs only. Avoiding heavy frameworks keeps the page fast and easy to debug in browser DevTools.
* **Data & Database (`devices_raw.csv`, `devices_clean.csv`, `devices.db`, `queries.sql`):** I preserved the original `devices_raw.csv` untouched as an audit baseline and stored the standardized records in a lightweight SQLite database (`devices.db`), queried with readable SQL statements in `queries.sql`.
* **Backup Estimator (`backup_estimator.py`):** A straightforward command-line Python script that validates user input, calculates total backup size and estimated transfer time, checks available storage, and warns when usage reaches 80% or more (`feature/low-space-warning` merged via Pull Request #1).

---

## 2. Screenshots of the 200 and 404 Requests

*(Screenshots are included in `ict_oel_zainabwaseem_584820.docx` under Task 1.)*

From the browser **Network** tab at `http://localhost:8000`:
| Status | Method | File | Meaning |
| :--- | :--- | :--- | :--- |
| **200 OK** | GET | `/` | Main HTML page loaded successfully (657 B) |
| **200 OK** | GET | `style.css` | Stylesheet loaded successfully (101 B) |
| **404 Not Found** | GET | `missing-banner.png` | Deliberate missing image; server responded correctly |
| **404 Not Found** | GET | `favicon.ico` | Browser requested a default icon that does not exist |

**Key takeaway:** A `404` status does **not** mean the server is down—it means the server is running and replied, and simply could not find the requested file.

---

## 3. Data Cleaning Decisions and Query Results

### Data Cleaning Decisions (`devices_raw.csv` → `devices_clean.csv`)
* Removed extra spaces after commas in the header and rows.
* Standardized capitalization (`desktop`/`DESKTOP` → `Desktop`, `LAPTOP` → `Laptop`, `active` → `Active`).
* Removed the duplicate `D203` row that had a blank `assigned_to` value, keeping the complete `D203` record.

### SQL Queries & Results (`queries.sql` on `devices.db`)
*(Screenshot of DB Browser for SQLite execution is included in `ict_oel_zainabwaseem_584820.docx` under Task 2.)*

1. **Which devices need repair?**
   ```sql
   SELECT device_id, device_type, assigned_to
   FROM devices
   WHERE status = 'Repair';
   ```
2. **How many devices of each type exist?**
   ```sql
   SELECT device_type, COUNT(*) AS total
   FROM devices
   GROUP BY device_type;
   ```
3. **Which active devices are assigned to someone?**
   ```sql
   SELECT device_id, device_type, assigned_to
   FROM devices
   WHERE status = 'Active';
   ```
   **Verified output (3 rows returned in 10 ms):**
   | `device_id` | `device_type` | `assigned_to` |
   | :--- | :--- | :--- |
   | `D201` | Laptop | Ali |
   | `D202` | Desktop | Sara |
   | `D204` | Laptop | Hina |

---

## 4. Program Test Cases (`backup_estimator.py`)

*(Screenshots of both test runs are included in `ict_oel_zainabwaseem_584820.docx` under Task 3.)*

| Test Case | Input | Predicted Result | Actual Result |
| :--- | :--- | :--- | :--- |
| **Normal case** | 2 files (`500 MB`, `524 MB`), `2 GB` storage, `100 Mbps`, `1` copy | Total `1024 MB` vs `2048 MB` available; fits; `~81.92 s` | Single & total size `1024.00 MB`, available `2048.00 MB`, estimated time `81.92 seconds`, `Result: The backup FITS.` |
| **Invalid input** | `0` for number of files (also tested `-50` / non-numeric text) | Reject input and re-prompt without crashing | Printed `Please enter a whole number greater than 0.` and re-prompted cleanly |

---

## 5. Cloud and Virtual Machine Plan with the Risk Table

All project files use **fictional test data only** (no real student names, IDs, or passwords).

### Placement & Service-Model Matrix
| Artifact / Environment | Where It Lives | Service Model | Role & Access Rule |
| :--- | :--- | :--- | :--- |
| Active edits (`index.html`, `style.css`, `backup_estimator.py`, `devices.db`) | Local laptop (`campus-helpdesk`) | N/A (local) | Read/write during development; keep `devices_raw.csv` untouched |
| Versioned code & docs (`README.md`, `queries.sql`, `report.md`) | GitHub (`zainabw-w/campus-helpdesk`) | PaaS / SaaS-hosted repo | Public/team source control; PR reviews before merging to `main` |
| Read-only backup copies (`devices_clean.csv`, lab notes) | Cloud storage (e.g., Google Drive / OneDrive) | SaaS | Encrypted backup copy; view-only sharing, revoke after review |
| Isolated Linux test environment | Cloud VM (e.g., Linux VM instance) | IaaS | Ephemeral testing of scripts/utilities; SSH restricted, shut down when idle |

### Sharing & Revocation Drill
Shared one fictional sample file with **View-only** access, recorded verification notes, and revoked access immediately after the check finished so no link remained exposed.

### Risk Table & Mitigations
| Risk | Why It Matters | Mitigation |
| :--- | :--- | :--- |
| **Accidental data exposure** | Wrong link exposes lab or student records | Use fictional data only, apply view-only permissions, and revoke links after review |
| **Data loss or bad edits** | Someone overwrites or deletes records | Keep `devices_raw.csv` untouched; rely on Git PR reviews, commit history, and backups |
| **Unpatched / idle VM** | Exposed VM becomes a security target | Restrict SSH/firewall access, keep OS patched, and shut down VMs when idle |

---

## 6. One Problem You Faced, How You Solved It, and What You Would Improve

* **Problem faced:** When trying to open a Pull Request for `feature/low-space-warning`, GitHub showed *"There isn't anything to compare."* Running `git commit` initially reported *"nothing to commit, working tree clean"* because the edits to `backup_estimator.py` had not been saved on that branch yet. (I also noticed Windows saved `.gitignore` with a hidden `.txt` extension as `.gitignore.txt`.)
* **How I solved it:** I checked out `feature/low-space-warning`, added and saved the 80% low-space warning in `backup_estimator.py`, staged, committed (`5ef7d6f`), and pushed it to GitHub. Pull Request #1 (`zainabw-w/campus-helpdesk/pull/1`) was then reviewed by a classmate (`romaisakhan26`), merged into `main`, and pulled down locally (`git pull`). For `.gitignore.txt`, I ensured it is renamed to `.gitignore` on `main`.
* **What I would improve next:** Add automated unit tests for `backup_estimator.py` (including boundary checks right at 80% and 100% storage), add a simple web form on `index.html` connected to SQLite instead of static instructions, and store the `200`/`404` and query screenshots directly inside an `assets/` folder in the repository so they render inline in `report.md`.