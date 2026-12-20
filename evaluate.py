"""Measure top-two retrieval on the bundled agreement without hosted inference."""
from retrieval import retrieve

CASES = [
    ("Which job is the employee accepting?", "1. EMPLOYMENT"),
    ("What effort is expected of the employee?", "2. BEST EFFORTS"),
    ("How much is the annual salary?", "3. COMPENSATION"),
    ("Can I disclose client lists?", "4. CONFIDENTIALITY"),
    ("How much notice is needed to terminate?", "5. TERMINATION"),
    ("Which state's law governs the agreement?", "6. GOVERNING LAW"),
]


if __name__ == "__main__":
    hits = 0
    for question, target in CASES:
        passages = retrieve(question)
        found = any(item["text"].startswith(target) for item in passages)
        print("hit" if found else "miss", target)
        hits += found
    print(f"Hit@2 = {hits}/{len(CASES)}")
