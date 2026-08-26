from .schemas import RecommendationRequest, Recommendation

BATTERY_NOTICE = "Do not place damaged, swollen, leaking, or hot batteries in household waste. Do not puncture, charge, or disassemble them; use an authorized collection route."

def recommend(request: RecommendationRequest) -> Recommendation:
    if request.device_slug == "battery" or request.battery_hazard == "yes":
        return Recommendation(pathway="special-handling", rationale=["A battery hazard was reported.", "Damaged lithium-ion batteries require an authorized collection route."], safety_notice=BATTERY_NOTICE, next_action="Find authorized battery collection guidance.")
    if request.works == "yes" and request.goal == "keep":
        return Recommendation(pathway="reuse", rationale=["The device is working.", "Keeping a suitable device in use extends its useful life."], next_action="Back up important data and use safe, low-risk maintenance.")
    if request.works == "yes" and request.goal == "pass-on":
        return Recommendation(pathway="donate", rationale=["The device is working and you want to pass it on.", "A usable device may be suitable for reuse after secure data removal."], next_action="Confirm recipient criteria and erase personal data using the manufacturer guidance.")
    if request.goal == "keep" and request.works in {"no", "unsure"}:
        return Recommendation(pathway="repair", rationale=["The item may be repairable.", "A diagnosis is needed before replacing or recycling it."], next_action="Request a quote from a qualified repair provider; do not open damaged batteries or mains-powered devices.")
    return Recommendation(pathway="recycle", rationale=["The device is not being kept or passed on.", "A source-backed facility should confirm it accepts this item."], next_action="Find a suitable verified collection or recycling route.")
