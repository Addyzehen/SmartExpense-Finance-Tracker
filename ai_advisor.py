"""
ai_advisor.py - AI-Powered Budget Advisor for SmartExpense
Author: Advet Prakash Tambe

Uses rule-based AI logic + structured financial analysis to generate
personalised budget advice — simulating Generative AI financial coaching.
Can be extended to use OpenAI / Gemini API by swapping in the API call.
"""

import datetime


class AIAdvisor:

    # 50/30/20 Rule: Needs / Wants / Savings
    IDEAL_RATIOS = {
        "Food & Dining":    0.12,
        "Rent":             0.25,
        "Transport":        0.08,
        "Utilities":        0.05,
        "Healthcare":       0.05,
        "Groceries":        0.10,
        "Shopping":         0.05,
        "Entertainment":    0.04,
        "Education":        0.05,
        "Personal Care":    0.03,
        "Subscriptions":    0.02,
        "Travel":           0.03,
        "EMI / Loan":       0.10,
        "Savings":          0.20,
        "Other":            0.03,
    }

    SAVING_TIPS = {
        "Food & Dining":    "Try meal prepping at home 4 days a week — you can save up to 40% on food costs.",
        "Transport":        "Consider a monthly transit pass or carpooling to reduce commute costs significantly.",
        "Shopping":         "Use a 48-hour rule — wait 2 days before buying non-essentials to avoid impulse purchases.",
        "Entertainment":    "Look for free community events, free streaming days, or share subscriptions with family.",
        "Subscriptions":    "Audit your subscriptions monthly. Cancel any you haven't used in the last 30 days.",
        "Personal Care":    "DIY grooming for routine tasks; save salon visits for special occasions.",
        "Travel":           "Book flights 6-8 weeks in advance and travel mid-week for the best deals.",
        "Healthcare":       "Invest in preventive health (exercise, diet) to reduce long-term medical costs.",
    }

    def generate_advice(self, summary, cat_breakdown, budget):
        total_income = summary["total_income"]
        total_expense = summary["total_expense"]
        balance = total_income - total_expense
        savings_rate = (balance / total_income * 100) if total_income > 0 else 0
        month_name = datetime.date.today().strftime("%B %Y")

        lines = []
        lines.append("=" * 58)
        lines.append("  🤖 SMARTEXPENSE AI FINANCIAL ADVISOR")
        lines.append(f"  Analysis for: {month_name}")
        lines.append("=" * 58)

        # --- Overall Health Score ---
        score = self._calculate_score(savings_rate, budget, total_expense, cat_breakdown, total_income)
        bar = self._score_bar(score)
        lines.append(f"\n📊 Financial Health Score: {score}/100  {bar}")

        if score >= 80:
            lines.append("   Status: 🟢 Excellent — You're managing your money very well!")
        elif score >= 60:
            lines.append("   Status: 🟡 Good — Some areas need attention.")
        elif score >= 40:
            lines.append("   Status: 🟠 Fair — Take action to improve your finances.")
        else:
            lines.append("   Status: 🔴 Needs Improvement — Urgent changes recommended.")

        # --- Savings Analysis ---
        lines.append("\n" + "-" * 58)
        lines.append("  💰 SAVINGS ANALYSIS")
        lines.append("-" * 58)
        lines.append(f"  Current savings rate : {savings_rate:.1f}%")
        lines.append(f"  Recommended target   : 20.0%")
        lines.append(f"  Amount saved         : ₹{balance:,.2f}")

        if savings_rate >= 20:
            lines.append("  ✅ Great! You are meeting the recommended 20% savings target.")
            extra = balance - (total_income * 0.20)
            lines.append(f"  💡 You have ₹{extra:,.2f} extra. Consider investing it in:")
            lines.append("     • SIP Mutual Funds (long-term wealth building)")
            lines.append("     • Fixed Deposits (safe, guaranteed returns)")
            lines.append("     • Emergency fund (target: 6 months of expenses)")
        elif savings_rate >= 10:
            gap = (total_income * 0.20) - balance
            lines.append(f"  ⚠️  You need to save ₹{gap:,.2f} more to reach 20% target.")
            lines.append("  💡 Try the 'Pay Yourself First' method:")
            lines.append("     Automatically transfer 20% of income to savings on payday.")
        else:
            gap = (total_income * 0.20) - balance
            lines.append(f"  🚨 Low savings rate! Aim to cut expenses by ₹{gap:,.2f}.")
            lines.append("  💡 Immediate actions:")
            lines.append("     • Identify and eliminate your top 2 non-essential expenses")
            lines.append("     • Set a strict weekly spending limit")
            lines.append("     • Avoid credit card usage for non-essentials")

        # --- Category-wise Advice ---
        if cat_breakdown and total_income > 0:
            lines.append("\n" + "-" * 58)
            lines.append("  📂 SPENDING PATTERN ANALYSIS (vs Ideal Budget)")
            lines.append("-" * 58)

            overspent = []
            well_managed = []

            for cat, amt in cat_breakdown:
                actual_pct = (amt / total_income) * 100
                ideal_pct = self.IDEAL_RATIOS.get(cat, 0.05) * 100
                diff = actual_pct - ideal_pct

                if diff > 3:
                    overspent.append((cat, amt, actual_pct, ideal_pct, diff))
                else:
                    well_managed.append(cat)

            if overspent:
                lines.append("\n  ⚠️  Categories where you are overspending:")
                for cat, amt, actual, ideal, diff in overspent:
                    lines.append(f"\n  🔴 {cat}")
                    lines.append(f"     Spent: ₹{amt:,.2f} ({actual:.1f}% of income)")
                    lines.append(f"     Ideal: {ideal:.1f}% | Overspent by: {diff:.1f}%")
                    if cat in self.SAVING_TIPS:
                        lines.append(f"     💡 Tip: {self.SAVING_TIPS[cat]}")

            if well_managed:
                lines.append(f"\n  ✅ Well-managed categories: {', '.join(well_managed[:4])}")

        # --- Budget Status ---
        if budget:
            lines.append("\n" + "-" * 58)
            lines.append("  🎯 BUDGET TRACKING")
            lines.append("-" * 58)
            used_pct = (total_expense / budget) * 100
            remaining = budget - total_expense
            days_left = (datetime.date.today().replace(month=datetime.date.today().month % 12 + 1, day=1) - datetime.timedelta(days=1)).day - datetime.date.today().day

            lines.append(f"  Budget Used    : {used_pct:.1f}%  |  ₹{remaining:,.2f} remaining")
            lines.append(f"  Days left      : ~{days_left} days this month")

            if days_left > 0 and remaining > 0:
                daily_allowance = remaining / days_left
                lines.append(f"  Daily allowance: ₹{daily_allowance:,.2f}/day to stay on track")

        # --- Top Personalised Tips ---
        lines.append("\n" + "-" * 58)
        lines.append("  🧠 AI PERSONALISED RECOMMENDATIONS")
        lines.append("-" * 58)
        lines.append("  Based on your spending profile this month:\n")

        tips = self._generate_personalised_tips(savings_rate, cat_breakdown, total_income, budget, total_expense)
        for i, tip in enumerate(tips, 1):
            lines.append(f"  {i}. {tip}")

        lines.append("\n" + "=" * 58)
        lines.append("  Keep tracking daily for best results! 💪")
        lines.append("=" * 58)

        return "\n".join(lines)

    def _calculate_score(self, savings_rate, budget, total_expense, cat_breakdown, total_income):
        score = 50  # base score

        # Savings rate contribution (max 30 pts)
        if savings_rate >= 20:
            score += 30
        elif savings_rate >= 15:
            score += 22
        elif savings_rate >= 10:
            score += 15
        elif savings_rate >= 5:
            score += 8
        else:
            score -= 10

        # Budget adherence (max 15 pts)
        if budget:
            used = total_expense / budget
            if used <= 0.8:
                score += 15
            elif used <= 1.0:
                score += 8
            else:
                score -= 15

        # Category balance (max 5 pts)
        if cat_breakdown and total_income > 0:
            over_count = sum(
                1 for cat, amt in cat_breakdown
                if (amt / total_income) > self.IDEAL_RATIOS.get(cat, 0.05) * 1.3
            )
            if over_count == 0:
                score += 5
            elif over_count <= 2:
                score += 2

        return max(0, min(100, score))

    def _score_bar(self, score):
        filled = int(score / 5)
        empty = 20 - filled
        return f"[{'█' * filled}{'░' * empty}]"

    def _generate_personalised_tips(self, savings_rate, cat_breakdown, total_income, budget, total_expense):
        tips = []
        top_cats = [c[0] for c in cat_breakdown[:3]] if cat_breakdown else []

        if savings_rate < 10:
            tips.append("🔑 Set up an automatic transfer of 10% of your income to a savings account on payday.")
        if "Food & Dining" in top_cats:
            tips.append("🍱 Your food spending is high. Try cooking at home 5x per week — save ₹2,000–₹4,000/month easily.")
        if "Shopping" in top_cats:
            tips.append("🛍️ Unsubscribe from shopping apps/notifications for 30 days and track the difference.")
        if "Entertainment" in top_cats:
            tips.append("🎬 Share OTT subscriptions with a family member — cut entertainment costs by 50%.")
        if "Transport" in top_cats:
            tips.append("🚌 Consider monthly metro/bus pass — it can save 30-40% vs daily travel costs.")
        if budget and total_expense > budget:
            tips.append("📛 You've exceeded your monthly budget. Freeze all non-essential spending immediately.")
        if savings_rate >= 20:
            tips.append("🚀 You're saving well! Consider starting a ₹500/month SIP in an index fund for long-term growth.")

        tips.append("📱 Track every expense, no matter how small — awareness is the first step to control.")
        tips.append("🎯 Review this report every month and adjust your budget based on real spending patterns.")

        return tips[:6]
