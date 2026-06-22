from langchain_core.tools import tool


# ==========================================================
# SAMPLE POLICY DATA
# ==========================================================

POLICIES = [
    {
        "name": "HDFC Ergo Optima Secure",
        "premium": 16800,
        "claim_settlement_ratio": 95,
        "waiting_period": 30,
        "copay": 0,
    },
    {
        "name": "Star Health Family Optima",
        "premium": 18400,
        "claim_settlement_ratio": 88,
        "waiting_period": 30,
        "copay": 10,
    },
    {
        "name": "ICICI Lombard Health AdvantEdge",
        "premium": 17500,
        "claim_settlement_ratio": 92,
        "waiting_period": 30,
        "copay": 0,
    },
    {
        "name": "Niva Bupa ReAssure",
        "premium": 17200,
        "claim_settlement_ratio": 91,
        "waiting_period": 30,
        "copay": 0,
    },
    {
        "name": "Care Supreme",
        "premium": 16900,
        "claim_settlement_ratio": 93,
        "waiting_period": 30,
        "copay": 0,
    }
]


# ==========================================================
# TOOL 1 - INTENT ROUTER ENGINE
# ==========================================================

@tool
def detect_intent(user_query: str):
    """
    Detect the customer's intent.

    Returns:
    - insurance_recommendation
    - policy_comparison
    - premium_estimation
    - complaint
    - escalation
    - general_query
    """

    query = user_query.lower()

    if any(
        word in query
        for word in [
            "compare",
            "better policy",
            "which policy"
        ]
    ):
        intent = "policy_comparison"

    elif any(
        word in query
        for word in [
            "premium",
            "cost",
            "price"
        ]
    ):
        intent = "premium_estimation"

    elif any(
        word in query
        for word in [
            "complaint",
            "issue",
            "problem",
            "bad experience"
        ]
    ):
        intent = "complaint"

    elif any(
        word in query
        for word in [
            "manager",
            "human",
            "escalate"
        ]
    ):
        intent = "escalation"

    elif any(
        word in query
        for word in [
            "coverage",
            "insurance",
            "recommend"
        ]
    ):
        intent = "insurance_recommendation"

    else:
        intent = "general_query"

    return {
        "intent": intent
    }


# ==========================================================
# TOOL 2 - SENTIMENT ANALYSER ENGINE
# ==========================================================

@tool
def analyze_sentiment(text: str):
    """
    Analyze customer sentiment.

    Returns:
    - Positive
    - Neutral
    - Negative
    """

    text = text.lower()

    negative_words = [
        "angry",
        "bad",
        "worst",
        "terrible",
        "issue",
        "problem",
        "fraud",
        "disappointed"
    ]

    positive_words = [
        "good",
        "great",
        "excellent",
        "happy",
        "satisfied",
        "thank you"
    ]

    if any(
        word in text
        for word in negative_words
    ):
        sentiment = "Negative"

    elif any(
        word in text
        for word in positive_words
    ):
        sentiment = "Positive"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment
    }

# ==========================================================
# TOOL 3 - COMPLAINT HANFDLING ENGINE
# ==========================================================

@tool
def complaint_handler(
    customer_name: str,
    complaint_text: str
):
    """
    Register and classify customer complaints.
    """

    severity = "Low"

    complaint_text = complaint_text.lower()

    if any(
        word in complaint_text
        for word in [
            "fraud",
            "claim rejected",
            "legal",
            "lawsuit"
        ]
    ):
        severity = "High"

    elif any(
        word in complaint_text
        for word in [
            "delay",
            "poor service",
            "issue"
        ]
    ):
        severity = "Medium"

    return {
        "customer_name": customer_name,
        "severity": severity,
        "status": "Complaint Registered"
    }

# ==========================================================
# TOOL 4 - HUMAN ESCALATIONENGINE
# ==========================================================

@tool
def escalate_to_human(
    issue_type: str,
    severity: str
):
    """
    Escalate customer cases to a human support team.
    """

    escalation_required = False

    if severity.lower() in [
        "high",
        "critical"
    ]:
        escalation_required = True

    return {
        "issue_type": issue_type,
        "severity": severity,
        "escalation_required":
            escalation_required,
        "assigned_team":
            (
                "Customer Resolution Team"
                if escalation_required
                else "Standard Support"
            )
    }

# ==========================================================
# TOOL 5 - NEEDS ASSESSMENT ENGINE
# ==========================================================

@tool
def needs_assessment(
    age: int,
    income: int,
    dependents: int,
    existing_life_cover: int = 0,
    existing_health_cover: int = 0,
):
    """
    Assess insurance needs and identify coverage gaps.

    Use this tool when the customer asks:
    - What insurance do I need?
    - How much life cover should I buy?
    - What coverage is suitable for my family?
    - What are my insurance gaps?
    - Recommend insurance for my profile

    Inputs:
    - age
    - annual income
    - number of dependents
    - existing life cover
    - existing health cover

    Returns:
    Recommended life cover, health cover, coverage gaps and priority.
    """

    try:

        recommended_life_cover = income * 10

        if dependents > 0:
            recommended_life_cover += (
                dependents * 1000000
            )

        if age < 40:
            recommended_life_cover *= 1.2

        recommended_life_cover = int(
            recommended_life_cover
        )

        recommended_health_cover = 1000000

        if dependents >= 2:
            recommended_health_cover = 1500000

        life_gap = max(
            0,
            recommended_life_cover -
            existing_life_cover
        )

        health_gap = max(
            0,
            recommended_health_cover -
            existing_health_cover
        )

        priority = (
            "Life Insurance"
            if life_gap >= health_gap
            else "Health Insurance"
        )

        return {
            "recommended_life_cover":
                recommended_life_cover,
            "recommended_health_cover":
                recommended_health_cover,
            "life_cover_gap":
                life_gap,
            "health_cover_gap":
                health_gap,
            "priority":
                priority,
        }

    except Exception as exc:

        return {
            "error": str(exc)
        }


# ==========================================================
# TOOL 6 - POLICY COMPARISON TOOL
# ==========================================================

@tool
def compare_policies(policy_names: str):
    """
    Compare insurance policies and recommend the best option.

    Use this tool when the customer asks:
    - Compare policies
    - Which policy is better?
    - Compare HDFC Ergo and Star Health
    - Best health insurance plan
    - Compare multiple insurance providers

    Input example:
    'HDFC Ergo Optima Secure, Star Health Family Optima'

    Returns:
    Recommended policy and comparison details.
    """

    try:

        policy_list = [
            p.strip()
            for p in policy_names.split(",")
        ]

        selected = [
            policy
            for policy in POLICIES
            if policy["name"] in policy_list
        ]

        if not selected:

            return {
                "error":
                    "No matching policies found"
            }

        best_policy = max(
            selected,
            key=lambda x: (
                x["claim_settlement_ratio"],
                -x["premium"]
            )
        )

        return {
            "compared_policies": selected,
            "recommended_policy":
                best_policy["name"],
            "reason":
                (
                    f"Higher claim settlement ratio "
                    f"({best_policy['claim_settlement_ratio']}%) "
                    f"with competitive premium."
                )
        }

    except Exception as exc:

        return {
            "error": str(exc)
        }


# ==========================================================
# TOOL 7 - PREMIUM ESTIMATOR
# ==========================================================

@tool
def estimate_premium(
    age: int,
    coverage_amount: int,
    policy_type: str,
    smoker: bool = False
):
    """
    Estimate insurance premium.

    Use this tool when the customer asks:
    - What will my premium be?
    - Estimate premium
    - How much does this policy cost?
    - Annual premium
    - Monthly premium
    - Premium for 1Cr term plan
    - Health insurance premium estimate

    Inputs:
    - age
    - coverage amount
    - policy type (term / health)
    - smoker status

    Returns:
    Annual and monthly premium estimates.
    """

    try:

        policy_type = policy_type.lower()

        if policy_type == "term":

            annual_premium = (
                coverage_amount / 100000
            ) * 120

        elif policy_type == "health":

            annual_premium = (
                coverage_amount / 100000
            ) * 1800

        else:

            annual_premium = (
                coverage_amount / 100000
            ) * 300

        if age > 40:
            annual_premium *= 1.25

        if age > 50:
            annual_premium *= 1.5

        if smoker:
            annual_premium *= 1.30

        annual_premium = round(
            annual_premium,
            2
        )

        return {
            "policy_type":
                policy_type,
            "coverage_amount":
                coverage_amount,
            "annual_premium":
                annual_premium,
            "monthly_premium":
                round(
                    annual_premium / 12,
                    2
                )
        }

    except Exception as exc:

        return {
            "error": str(exc)
        }


# ==========================================================
# TOOL REGISTRY
# ==========================================================

INSURANCE_TOOLS = [
    needs_assessment,
    compare_policies,
    estimate_premium,
    detect_intent,
    analyze_sentiment,
    complaint_handler,
    escalate_to_human
]


# ==========================================================
# STARTUP VALIDATION
# ==========================================================

print(
    "Loaded Insurance Tools:",
    [tool.name for tool in INSURANCE_TOOLS]
)