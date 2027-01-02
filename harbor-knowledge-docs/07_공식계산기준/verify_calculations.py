# -*- coding: utf-8 -*-
"""07_공식계산기준 테스트 사례 검증기 (교육용 예시 데이터).

rules/ 와 tests/ 를 읽어 기대값을 독립적으로 다시 계산하고 비교한다.
실행: python verify_calculations.py
"""
import calendar
import datetime as dt
import json
import math
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRICE = {"BACKUP_BASIC": 19000, "BACKUP_PRO": 49000, "DATAHUB_STANDARD": 39000, "DATAHUB_ENTERPRISE": 129000}
ANNUAL_RATE = {"BACKUP_BASIC": Fraction(15, 100), "BACKUP_PRO": Fraction(15, 100), "DATAHUB_STANDARD": Fraction(15, 100), "DATAHUB_ENTERPRISE": Fraction(20, 100)}
CAP = {"BACKUP_BASIC": 500, "BACKUP_PRO": 2000, "DATAHUB_STANDARD": 1000, "DATAHUB_ENTERPRISE": 10000}
DISC = {
    "DISC-ANNUAL-15": (Fraction(15, 100), "payment"),
    "DISC-ANNUAL-DHENT-20": (Fraction(20, 100), "payment"),
    "DISC-EDU-10": (Fraction(10, 100), "customer"),
    "DISC-NPO-10": (Fraction(10, 100), "customer"),
    "PROMO-WELCOME-2026Q4": (Fraction(10, 100), "promo"),
}

def d(s):
    return dt.date.fromisoformat(s)

def add_months(x, n):
    y = x.year + (x.month - 1 + n) // 12
    m = (x.month - 1 + n) % 12 + 1
    return dt.date(y, m, min(x.day, calendar.monthrange(y, m)[1]))

def fl(x):
    return math.floor(x)

def rh(x):
    return int((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1), rounding=ROUND_HALF_UP))

def prepaid(plan):
    return fl(PRICE[plan] * (1 - ANNUAL_RATE[plan])) * 12

def prorate(i):
    s = d(i["signup_date"])
    dim = calendar.monthrange(s.year, s.month)[1]
    used = dim - s.day + 1
    return {"days_in_month": dim, "billable_days": used, "amount_krw": fl(Fraction(PRICE[i["plan"]] * used, dim))}

def remain(i):
    s, c = d(i["term_start"]), d(i["cancel_effective_date"])
    e = add_months(s, 12) - dt.timedelta(days=1)
    if not (s <= c <= e):
        return {"error": "CALC_E005"}
    total = (e - s).days + 1
    used = (c - s).days + 1
    rem = total - used
    return {"term_end": e.isoformat(), "total_days": total, "used_days": used, "remaining_days": rem,
            "prepaid_krw": prepaid(i["plan"]), "remaining_fee_krw": fl(Fraction(prepaid(i["plan"]) * rem, total))}

def rem_months(start, cancel):
    s, c = d(start), d(cancel)
    k = 0
    while add_months(s, k + 1) <= c:
        k += 1
    b0, b1 = add_months(s, k), add_months(s, k + 1)
    return Fraction(12 - k) - Fraction((c - b0).days + 1, (b1 - b0).days)

def penalty(i):
    if i.get("exempt_code"):
        return {"penalty_krw": 0, "exempt_code": i["exempt_code"]}
    if i["billing"] == "monthly":
        return {"penalty_krw": 0, "remaining_months": None}
    rm = rem_months(i["term_start"], i["cancel_effective_date"])
    return {"remaining_months": float(round(rm, 4)), "remaining_months_fraction": f"{rm.numerator}/{rm.denominator}",
            "penalty_krw": fl(PRICE[i["plan"]] * rm * Fraction(1, 10))}

def refund(i):
    s, r = d(i["term_start"]), d(i["request_date"])
    if i["billing"] == "monthly":
        paid = PRICE[i["plan"]] - i.get("promo_discount_krw", 0)
        if (r - s).days <= 7 and not i["used_paid_features"]:
            return {"paid_krw": paid, "refund_krw": paid, "reason": "결제 후 7일 이내, 유료 기능 미사용: 전액 환불"}
        return {"paid_krw": paid, "refund_krw": 0, "reason": "월 결제는 7일 경과 또는 사용 시 환불 없음, 결제 기간 말일까지 이용"}
    paid = prepaid(i["plan"])
    if (r - s).days <= 7 and not i["used_paid_features"]:
        return {"paid_krw": paid, "refund_krw": paid, "penalty_krw": 0, "reason": "결제 후 7일 이내, 유료 기능 미사용: 전액 환불"}
    rem = remain({"plan": i["plan"], "term_start": i["term_start"], "cancel_effective_date": i["request_date"]})
    if "error" in rem:
        return rem
    p = penalty({"plan": i["plan"], "billing": "annual", "term_start": i["term_start"], "cancel_effective_date": i["request_date"], "exempt_code": i.get("exempt_code")})["penalty_krw"]
    return {"paid_krw": paid, "remaining_fee_krw": rem["remaining_fee_krw"], "remaining_days": rem["remaining_days"], "total_days": rem["total_days"],
            "penalty_krw": p, "refund_krw": max(0, rem["remaining_fee_krw"] - p), "extra_charge_krw": max(0, p - rem["remaining_fee_krw"]),
            "reason": "연간 선결제 중도 해지: 잔여 이용료에서 위약금을 뺌"}

def discount(i):
    plan, billing, cust = i["plan"], i["billing"], i["customer"]
    base = PRICE[plan]
    rejected, groups = [], {}
    for code in i["discount_codes"]:
        if code not in DISC:
            rejected.append({"code": code, "reason": "등록되지 않은 할인"}); continue
        if code == "DISC-ANNUAL-15" and (plan == "DATAHUB_ENTERPRISE" or billing != "annual"):
            rejected.append({"code": code, "reason": "대상 요금제 아님" if plan == "DATAHUB_ENTERPRISE" else "결제 주기 조건 불일치"}); continue
        if code == "DISC-ANNUAL-DHENT-20" and (plan != "DATAHUB_ENTERPRISE" or billing != "annual"):
            rejected.append({"code": code, "reason": "대상 요금제 아님" if plan != "DATAHUB_ENTERPRISE" else "결제 주기 조건 불일치"}); continue
        if code == "PROMO-WELCOME-2026Q4" and plan not in ("BACKUP_BASIC", "BACKUP_PRO"):
            rejected.append({"code": code, "reason": "대상 요금제 아님"}); continue
        if code == "PROMO-WELCOME-2026Q4" and not i["promo_active"]:
            rejected.append({"code": code, "reason": "프로모션 기간 아님"}); continue
        if code == "DISC-EDU-10" and cust != "education":
            rejected.append({"code": code, "reason": "교육기관 인증 고객만 대상"}); continue
        if code == "DISC-NPO-10" and cust != "nonprofit":
            rejected.append({"code": code, "reason": "비영리단체 인증 고객만 대상"}); continue
        groups.setdefault(DISC[code][1], []).append(code)
    chosen = []
    for g, lst in groups.items():
        lst = sorted(lst, key=lambda c: -DISC[c][0])
        chosen.append(lst[0])
        for c in lst[1:]:
            rejected.append({"code": c, "reason": "같은 할인 그룹 안에서는 하나만 적용"})
    if "payment" in groups and "promo" in groups:
        pay = [c for c in chosen if DISC[c][1] == "payment"][0]
        pro = [c for c in chosen if DISC[c][1] == "promo"][0]
        drop = pro if DISC[pay][0] >= DISC[pro][0] else pay
        chosen.remove(drop)
        rejected.append({"code": drop, "reason": "연간 결제 할인과 프로모션은 중복 불가, 할인율이 큰 쪽만 적용"})
    price, steps = Fraction(base), []
    for c in sorted(chosen, key=lambda c: ["payment", "customer", "promo"].index(DISC[c][1])):
        price *= (1 - DISC[c][0])
        steps.append({"code": c, "price_after_exact": f"{float(price):.2f}"})
    capped = price < Fraction(base) * Fraction(7, 10)
    if capped:
        price = Fraction(base) * Fraction(7, 10)
    final = fl(price)
    return {"base_monthly_krw": base, "applied": sorted(chosen), "rejected": rejected, "steps": steps, "cap_applied": capped,
            "final_monthly_krw": final, "annual_charge_krw": final * 12 if billing == "annual" else None}

def tax(i):
    a = i["amount_krw"]
    if i["mode"] == "inclusive":
        s = rh(Fraction(a * 10, 11))
        return {"inclusive_krw": a, "supply_krw": s, "vat_krw": a - s}
    v = rh(Fraction(a, 10))
    return {"supply_krw": a, "vat_krw": v, "inclusive_krw": a + v}

def restore(i):
    used = i["used"] * (1000 if i["unit"] == "TB" else 1)
    need = max(10, math.ceil(Fraction(str(used)) * 2 / 10) * 10)
    return {"used_gb": used, "raw_double_gb": used * 2, "required_gb": need, "plan_capacity_gb": CAP[i["plan"]], "fits_in_plan": need <= CAP[i["plan"]]}

def rounding(case):
    cid = case["case_id"]
    if cid == "RND-01":
        x = Fraction(19000 * 16, 31)
        return {"exact": f"{float(x):.4f}", "floored_krw": fl(x), "if_rounded_krw": rh(x)}
    if cid == "RND-02":
        x = Fraction(41650 * 10, 11)
        s = rh(x)
        return {"exact": f"{float(x):.4f}", "rounded_supply_krw": s, "vat_krw": 41650 - s}
    if cid == "RND-03":
        x = Fraction(19000) * Fraction(85, 100) * Fraction(90, 100)
        return {"exact": f"{float(x):.4f}", "final_monthly_krw": fl(x)}
    if cid == "RND-04":
        rm = rem_months("2026-03-01", "2026-07-15")
        return {"penalty_krw": fl(49000 * rm * Fraction(1, 10))}

FUNCS = {"PRORATE-KR-01": lambda c: prorate(c["input"]), "REMAIN-KR-01": lambda c: remain(c["input"]),
         "PENALTY-KR-01": lambda c: penalty(c["input"]), "REFUND-KR-01": lambda c: refund(c["input"]),
         "DISCOUNT-KR-01": lambda c: discount(c["input"]), "TAX-KR-01": lambda c: tax(c["input"]),
         "RESTORE-CAP-01": lambda c: restore(c["input"]), "ROUND-KR-01": rounding}

def main():
    total = failed = 0
    for rid, fn in FUNCS.items():
        rule_file = HERE / "rules" / f"{rid}.json"
        if not rule_file.exists():
            print("규칙 파일 없음:", rule_file); failed += 1
        data = json.loads((HERE / "tests" / f"{rid}.tests.json").read_text(encoding="utf-8"))
        ok = 0
        for c in data["cases"]:
            total += 1
            got = fn(c)
            if got == c["expected"]:
                ok += 1
            else:
                failed += 1
                print(f"불일치 {rid} {c['case_id']}: 기대 {c['expected']} / 계산 {got}")
        print(f"{rid}: {ok}/{len(data['cases'])} 통과")
    print(f"전체 {total - failed}/{total} 통과")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
