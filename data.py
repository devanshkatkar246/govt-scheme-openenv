"""
Dataset for Government Scheme Eligibility Environment.
Contains comprehensive citizen profiles (12+) and schemes database for Benefit Optimization.
"""

SCHEMES_DB = {
    "PM Kisan": {"benefit_amount": 6000, "priority_weight": 0.8},
    "Crop Insurance": {"benefit_amount": 2000, "priority_weight": 0.5},
    "IGNOAPS": {"benefit_amount": 3600, "priority_weight": 0.7},
    "Post Matric Scholarship OBC": {"benefit_amount": 5000, "priority_weight": 0.6},
    "IGNWPS": {"benefit_amount": 6000, "priority_weight": 0.7},
    "MGNREGA": {"benefit_amount": 10000, "priority_weight": 0.9},
    "PMAY-U": {"benefit_amount": 150000, "priority_weight": 0.8},
    "PMAY-G": {"benefit_amount": 120000, "priority_weight": 0.8},
    "NDIS": {"benefit_amount": 12000, "priority_weight": 0.95},
    "Jal Jeevan Mission": {"benefit_amount": 5000, "priority_weight": 0.6},
    "PM SVANidhi": {"benefit_amount": 10000, "priority_weight": 0.8},
    "MUDRA Yojana": {"benefit_amount": 50000, "priority_weight": 0.7},
    "PMMVY": {"benefit_amount": 5000, "priority_weight": 0.9},
    "Janani Suraksha Yojana": {"benefit_amount": 1400, "priority_weight": 0.5},
    "Handloom Weaver Scheme": {"benefit_amount": 10000, "priority_weight": 0.8},
    "Beti Bachao Beti Padhao": {"benefit_amount": 0, "priority_weight": 0.4},
    "Sukanya Samriddhi Yojana": {"benefit_amount": 50000, "priority_weight": 0.8},
    "National Means Cum Merit Scholarship": {"benefit_amount": 12000, "priority_weight": 0.7},
    "PM Van Dhan Yojana": {"benefit_amount": 15000, "priority_weight": 0.85},
    "Startup India Seed Fund": {"benefit_amount": 2000000, "priority_weight": 0.9},
    "Stand-Up India": {"benefit_amount": 1000000, "priority_weight": 0.8},
    "PM Kaushal Vikas Yojana": {"benefit_amount": 8000, "priority_weight": 0.7}
}

PROFILES = [
    {
        "id": "p1",
        "task": "medium",
        "profile": {"age": 35, "income": 50000, "category": "SC", "occupation": "farmer", "state": "UP", "rural_urban": "rural"},
        "eligible_schemes": ["PM Kisan", "Crop Insurance"],
        "best_scheme": "PM Kisan",
        "reasoning": "Farmer from low income group needing direct income support."
    },
    {
        "id": "p2",
        "task": "easy",
        "profile": {"age": 19, "income": 0, "category": "OBC", "occupation": "student", "state": "MH", "rural_urban": "urban"},
        "eligible_schemes": ["Post Matric Scholarship OBC"],
        "best_scheme": "Post Matric Scholarship OBC",
        "reasoning": "Student belonging to OBC category pursuing higher education."
    },
    {
        "id": "p3",
        "task": "hard",
        "profile": {"age": 28, "income": 0, "category": "General", "occupation": "unemployed", "disability": "locomotor", "state": "DL", "rural_urban": "urban"},
        "eligible_schemes": ["PMAY-U", "NDIS", "PM Kaushal Vikas Yojana"],
        "best_scheme": "NDIS",
        "reasoning": "Unemployed individual with disability requires NDIS as primary essential support over housing."
    },
    {
        "id": "p4",
        "task": "medium",
        "profile": {"age": 45, "income": 30000, "category": "SC", "occupation": "laborer", "gender": "female", "marital_status": "widow", "state": "BR", "rural_urban": "rural"},
        "eligible_schemes": ["IGNWPS", "MGNREGA"],
        "best_scheme": "MGNREGA",
        "reasoning": "Widow with low income also requires active guaranteed rural wage employment."
    },
    {
        "id": "p5",
        "task": "hard",
        "profile": {"age": 40, "income": 40000, "category": "ST", "occupation": "artisan", "state": "CG", "rural_urban": "rural"},
        "eligible_schemes": ["MGNREGA", "PMAY-G", "PM Van Dhan Yojana"],
        "best_scheme": "PMAY-G",
        "reasoning": "Tribal artisan primarily benefits immensely from housing scheme PMAY-G which offers highest value."
    },
    {
        "id": "p6",
        "task": "easy",
        "profile": {"age": 30, "income": 60000, "category": "OBC", "occupation": "street vendor", "state": "DL", "rural_urban": "urban"},
        "eligible_schemes": ["PM SVANidhi", "MUDRA Yojana"],
        "best_scheme": "PM SVANidhi",
        "reasoning": "Urban street vendor specifically targeted by PM SVANidhi micro-credit."
    },
    {
        "id": "p7",
        "task": "medium",
        "profile": {"age": 25, "income": 40000, "category": "General", "gender": "female", "health_status": "pregnant", "state": "RJ", "rural_urban": "urban"},
        "eligible_schemes": ["PMMVY", "Janani Suraksha Yojana"],
        "best_scheme": "PMMVY",
        "reasoning": "Pregnant woman requiring substantial maternity monetary benefit."
    },
    {
        "id": "p8",
        "task": "hard",
        "profile": {"age": 29, "income": 200000, "category": "General", "gender": "female", "occupation": "startup founder", "state": "KA", "rural_urban": "urban"},
        "eligible_schemes": ["Startup India Seed Fund", "Stand-Up India"],
        "best_scheme": "Startup India Seed Fund",
        "reasoning": "Women entrepreneur and startup founder targeting seed funding."
    },
    {
        "id": "p9",
        "task": "easy",
        "profile": {"age": 12, "income": 20000, "category": "General", "gender": "female", "occupation": "student", "state": "HR", "rural_urban": "rural"},
        "eligible_schemes": ["Beti Bachao Beti Padhao", "Sukanya Samriddhi Yojana", "National Means Cum Merit Scholarship"],
        "best_scheme": "Sukanya Samriddhi Yojana",
        "reasoning": "Young girl child secures future via high interest savings scheme SSY."
    },
    {
        "id": "p10",
        "task": "medium",
        "profile": {"age": 60, "income": 15000, "category": "SC", "occupation": "retired", "state": "UP", "rural_urban": "rural"},
        "eligible_schemes": ["IGNOAPS", "MGNREGA"],
        "best_scheme": "IGNOAPS",
        "reasoning": "Elderly citizen requires passive pension support."
    },
    {
        "id": "p11",
        "task": "hard",
        "profile": {"age": 22, "income": 0, "category": "General", "occupation": "unemployed", "state": "MP", "rural_urban": "urban"},
        "eligible_schemes": ["PM Kaushal Vikas Yojana", "MUDRA Yojana"],
        "best_scheme": "PM Kaushal Vikas Yojana",
        "reasoning": "Urban youth needs skill development to secure a job."
    },
    {
        "id": "p12",
        "task": "easy",
        "profile": {"age": 55, "income": 50000, "category": "General", "occupation": "weaver", "state": "AP", "rural_urban": "rural"},
        "eligible_schemes": ["Handloom Weaver Scheme"],
        "best_scheme": "Handloom Weaver Scheme",
        "reasoning": "Artisan needs Handloom Weaver scheme access."
    }
]

# Inject benefit metrics deeply into PROFILES for reference if needed
for p in PROFILES:
    best = p["best_scheme"]
    if best in SCHEMES_DB:
        p["benefit"] = SCHEMES_DB[best]["benefit_amount"]

def get_profiles_by_task(task_type: str):
    """Returns profiles matching the given task difficulty."""
    return [p for p in PROFILES if p["task"] == task_type]
