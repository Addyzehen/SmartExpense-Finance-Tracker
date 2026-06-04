# 💰 SmartExpense — AI-Powered Personal Finance Tracker

> A real-world personal finance management CLI app built with Python, SQLite, and AI-powered budget intelligence.

**By Advet Prakash Tambe** | B.Sc. IT Final Year Project — University of Mumbai, 2026  
🔗 [github.com/Addyzehen](https://github.com/Addyzehen) | 📧 addy.t786@gmail.com

---

## 🚀 What It Does

SmartExpense helps you take full control of your personal finances by:

- 📥 **Tracking income & expenses** across 15+ categories
- 📊 **Visual monthly summaries** with ASCII bar charts
- 🤖 **AI Budget Advisor** — analyses your spending patterns and gives personalised advice
- 🎯 **Monthly budget setting** with real-time tracking and alerts
- 📈 **50/30/20 Rule Checker** — Needs / Wants / Savings analysis
- 📤 **CSV Export** for spreadsheet analysis
- 🔍 **Search transactions** by category or description
- 💡 **Financial Health Score** (0–100) calculated from your spending behaviour

---

## 🖥️ Demo Screenshot

```
============================================================
       💰 SMARTEXPENSE - AI Finance Tracker 💰
       By Advet Tambe | github.com/Addyzehen
============================================================

📊 Financial Health Score: 85/100  [█████████████████░░░]
   Status: 🟢 Excellent — You're managing your money very well!

💰 SAVINGS ANALYSIS
  Current savings rate : 68.4%
  Recommended target   : 20.0%
  ✅ Great! Consider investing extra ₹21,800 in SIP Mutual Funds.

📊 INCOME vs EXPENSE
  Income  │████████████████████████████████████████│ ₹ 45,000.00
  Expense │████████████                            │ ₹ 14,200.00
  Balance │░░░░░░░░░░░░░░░░░░░░░░░░░░░             │ +₹30,800.00

🎯 50/30/20 RULE CHECK
  Needs    24.4%  ✅   Wants   7.1%  ✅   Savings  68.4%  ✅
```

---

## 🛠️ Tech Stack

| Layer        | Technology               |
|--------------|--------------------------|
| Language     | Python 3.x               |
| Database     | SQLite3 (via `sqlite3`)  |
| AI Engine    | Rule-based AI Advisor (extendable to OpenAI/Gemini API) |
| Charts       | ASCII visualisation      |
| Export       | CSV via Python `csv` module |
| Interface    | Command-Line Interface (CLI) |

---

## 📁 Project Structure

```
SmartExpense/
│
├── smartexpense.py      # 🏠 Main application entry point
├── database.py          # 🗄️  SQLite database handler (CRUD operations)
├── ai_advisor.py        # 🤖 AI Budget Advisor engine
├── charts.py            # 📈 ASCII chart & report generator
├── reports.py           # 📄 Monthly report generator
├── requirements.txt     # 📦 Dependencies
│
├── data/
│   └── smartexpense.db  # SQLite database (auto-created on first run)
│
├── reports/             # 📤 CSV exports & monthly reports
└── charts/              # 📊 Generated ASCII chart files
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Addyzehen/SmartExpense-Finance-Tracker.git
cd SmartExpense-Finance-Tracker
```

### 2. Make sure Python 3 is installed
```bash
python --version   # Should be 3.8 or higher
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python smartexpense.py
```

> No additional setup needed — the SQLite database is auto-created on first run!

---

## 🎮 How to Use

| Menu Option | What It Does |
|-------------|--------------|
| `1` Add Income | Log salary, freelance, business, gift, etc. |
| `2` Add Expense | Log food, rent, transport, shopping, etc. |
| `3` View Summary | Monthly income/expense/balance + category breakdown |
| `4` View Transactions | See last 20 transactions |
| `5` AI Budget Advice | Get personalised AI financial recommendations |
| `6` Generate Chart | ASCII bar chart of your income vs expenses |
| `7` Export to CSV | Download all transactions as a spreadsheet |
| `8` Set Budget | Set a monthly spending limit |
| `9` Search | Find transactions by keyword |

---

## 🤖 About the AI Advisor

The AI Advisor module (`ai_advisor.py`) analyses your spending data and:

- Calculates a **Financial Health Score** (0–100)
- Compares your spending against **ideal budget ratios** (based on the 50/30/20 rule)
- Identifies **overspending categories** with specific saving tips
- Generates **personalised recommendations** based on your actual patterns
- Tracks your **savings rate** vs the recommended 20% target
- Provides **investment suggestions** when you're saving well

The AI engine is built with rule-based logic and can be extended to use **OpenAI GPT-4** or **Google Gemini API** for natural language financial coaching.

---

## 💡 Real-World Problem Solved

> Over **70% of Indian millennials** lack structured personal finance tools. Most people track expenses mentally or in scattered notes, leading to overspending and zero savings.

SmartExpense provides a **free, offline, privacy-first** solution that works without any internet connection, subscription, or data sharing.

---

## 🔮 Future Enhancements

- [ ] Web UI using Flask/Django
- [ ] OpenAI / Gemini API integration for conversational AI advice
- [ ] UPI / bank statement import (PDF parser)
- [ ] Multi-user support
- [ ] Mobile app (Android via Kivy)
- [ ] Investment portfolio tracker

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👨‍💻 About the Developer

**Advet Prakash Tambe**  
B.Sc. Information Technology — University of Mumbai (2026)  
DAPD Certified — ICIT Institute  
Certified in Generative AI, Prompt Engineering & Digital Marketing  

🔗 [LinkedIn](https://www.linkedin.com/in/advet-tambe-866591240/) | 🐙 [GitHub](https://github.com/Addyzehen)

---

*Built with ❤️ in Mumbai, India*
